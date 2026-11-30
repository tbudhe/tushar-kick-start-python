import asyncio
import os
import sys
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from langgraph.graph import START, END, StateGraph
from langgraph.graph.message import add_messages
from mcp import Client, StdioServerParameters

load_dotenv()

DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:agent@localhost:5432/agent")
SERVER = StdioServerParameters(command=sys.executable,
                               args=["-m", "agents.day79_campaign_server"])
model = ChatAnthropic(model="claude-opus-4-8", api_key=os.getenv("CLAUDE_API_KEY"))
SYSTEM = SystemMessage("Always call get_price for any price question.")
WRITE_TOOLS = {"publish_campaign"}     # HITL gate stays in the AGENT, not the server


class State(TypedDict):
    messages: Annotated[list, add_messages]


def build_graph(client, model_with_tools, checkpointer):    # CHANGED: checkpointer passed in
    async def agent(state: State) -> dict:
        response = await model_with_tools.ainvoke([SYSTEM] + state["messages"])
        if response.tool_calls:
            print(f"[agent] tool_calls: {[c['name'] for c in response.tool_calls]}")
        else:
            print(f"[agent] text: {response.content}")
        return {"messages": [response]}

    async def tools(state: State) -> dict:
        results = []
        for tc in state["messages"][-1].tool_calls:
            name, args = tc["name"], tc["args"]
            approved = True
            if name in WRITE_TOOLS:                                  # HITL gate: writes only
                print(f"Agent wants to run: {name}({args})")
                approved = input("Approve? (y/n) ").strip().lower() == "y"
            if approved:
                result = await client.call_tool(name, args)
                output = result.content[0].text
            else:
                output = "DENIED: a human rejected this action."
            print(f"[tools] {name} --> {output}")
            results.append(ToolMessage(content=output, tool_call_id=tc["id"]))
        return {"messages": results}

    def should_continue(state: State) -> str:
        return "tools" if state["messages"][-1].tool_calls else END

    builder = StateGraph(State)
    builder.add_node("agent", agent)
    builder.add_node("tools", tools)
    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent", should_continue, {"tools": "tools", END: END})
    builder.add_edge("tools", "agent")
    return builder.compile(checkpointer=checkpointer)        # CHANGED: Postgres, not InMemorySaver


async def main(run):
    async with Client(SERVER) as client, \
               AsyncPostgresSaver.from_conn_string(DB_URL) as checkpointer:   # NEW: opened here, inside async
        await checkpointer.setup()                           # CREATE TABLE IF NOT EXISTS
        listing = await client.list_tools()
        claude_tools = [{"name": t.name,
                         "description": t.description,
                         "input_schema": t.input_schema}
                        for t in listing.tools]
        print("tools from server:", [t["name"] for t in claude_tools])
        graph = build_graph(client, model.bind_tools(claude_tools), checkpointer)

        config = {"configurable": {"thread_id": "mcp"}, "recursion_limit": 10}
        if run == "1":
            turns = ["What's the price of YNXT?", "Publish the campaign 'Spring Sale'."]
        else:
            turns = ["Which campaign did I just publish? Just the name."]
        for i, text in enumerate(turns, start=1):
            print(f"===== run {run} | TURN {i} | {text} =====")
            await graph.ainvoke({"messages": [HumanMessage(text)]}, config=config)


asyncio.run(main(sys.argv[1]))