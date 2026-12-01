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
from langgraph.types import Command, interrupt             # Command = the resume message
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


def build_graph(client, model_with_tools, checkpointer):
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
            if name in WRITE_TOOLS:
                print(f"[tools] pausing for approval: {name}({args})")
                approved = interrupt({"tool": name, "args": args})   # CHANGED: was input("Approve?")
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
    return builder.compile(checkpointer=checkpointer)


async def main(mode):
    async with Client(SERVER) as client, \
               AsyncPostgresSaver.from_conn_string(DB_URL) as checkpointer:
        await checkpointer.setup()
        listing = await client.list_tools()
        claude_tools = [{"name": t.name,
                         "description": t.description,
                         "input_schema": t.input_schema}
                        for t in listing.tools]
        print("tools from server:", [t["name"] for t in claude_tools])
        graph = build_graph(client, model.bind_tools(claude_tools), checkpointer)

        config = {"configurable": {"thread_id": "http-step1"}, "recursion_limit": 10}
        if mode == "start":
            result = await graph.ainvoke(
                {"messages": [HumanMessage("Publish the campaign 'Spring Sale'.")]}, config=config)
            print("paused with:", result.get("__interrupt__"))
        else:
            result = await graph.ainvoke(Command(resume=True), config=config)   # NEW: approve
            print("final:", result["messages"][-1].content)


asyncio.run(main(sys.argv[1]))