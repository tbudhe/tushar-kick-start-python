from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from contextlib import asynccontextmanager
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
# Command = the resume message
from langgraph.types import Command, interrupt
from mcp import Client, StdioServerParameters

load_dotenv()

DB_URL = os.getenv(
    "DATABASE_URL", "postgresql://postgres:agent@localhost:5432/agent")
SERVER = StdioServerParameters(command=sys.executable,
                               args=["-m", "agents.day79_campaign_server"])
model = ChatAnthropic(model="claude-opus-4-8",
                      api_key=os.getenv("CLAUDE_API_KEY"))
SYSTEM = SystemMessage("Always call get_price for any price question.")
# HITL gate stays in the AGENT, not the server
WRITE_TOOLS = {"publish_campaign"}


class State(TypedDict):
    messages: Annotated[list, add_messages]


def build_graph(client, model_with_tools, checkpointer):
    async def agent(state: State) -> dict:
        # the FULL thread from Postgres
        to_send = [SYSTEM] + state["messages"]
        print(f"[agent] sending {len(to_send)} messages to Claude:")
        for i, m in enumerate(to_send):
            print(f"   {i} {type(m).__name__}: {str(m.content)[:60]}")
        response = await model_with_tools.ainvoke(to_send)
        if response.tool_calls:
            print(
                f"[agent] tool_calls: {[c['name'] for c in response.tool_calls]}")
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
                # CHANGED: was input("Approve?")
                approved = interrupt({"tool": name, "args": args})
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
    builder.add_conditional_edges("agent", should_continue, {
                                  "tools": "tools", END: END})
    builder.add_edge("tools", "agent")
    return builder.compile(checkpointer=checkpointer)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # runs ONCE when the server starts: open MCP client + Postgres, build the graph
    async with Client(SERVER) as client, \
            AsyncPostgresSaver.from_conn_string(DB_URL) as checkpointer:
        await checkpointer.setup()
        listing = await client.list_tools()
        claude_tools = [{"name": t.name,
                         "description": t.description,
                         "input_schema": t.input_schema}
                        for t in listing.tools]
        print("tools from server:", [t["name"] for t in claude_tools])
        app.state.graph = build_graph(
            client, model.bind_tools(claude_tools), checkpointer)
        yield          # the server handles requests while we wait here
    # leaving the async with = MCP + Postgres closed at shutdown


app = FastAPI(lifespan=lifespan)


class ChatRequest(BaseModel):          # like a zod schema for the request body
    thread_id: str
    message: str


@app.post("/chat")
async def chat(req: ChatRequest):
    config = {"configurable": {
        "thread_id": req.thread_id}, "recursion_limit": 10}
    result = await app.state.graph.ainvoke(
        {"messages": [HumanMessage(req.message)]}, config=config)
    if "__interrupt__" in result:
        # the dict from line 45's interrupt()
        paused = result["__interrupt__"][0].value
        return {"status": "waiting_for_approval",
                "tool": paused["tool"], "args": paused["args"]}
    return {"status": "done", "answer": result["messages"][-1].content}


@app.post("/chat/v2")
async def chat(req: ChatRequest):
    config = {"configurable": {
        "thread_id": req.thread_id}, "recursion_limit": 10}
    # READ only: latest checkpoint
    snapshot = await app.state.graph.aget_state(config)
    if snapshot.interrupts:                                # parked at interrupt()?
        raise HTTPException(
            status_code=409,
            detail=f"Thread {req.thread_id} is waiting for approval. Call /approve first.")
    result = await app.state.graph.ainvoke(
        {"messages": [HumanMessage(req.message)]}, config=config)
    if "__interrupt__" in result:
        # the dict from line 45's interrupt()
        paused = result["__interrupt__"][0].value
        return {"status": "waiting_for_approval",
                "tool": paused["tool"], "args": paused["args"]}
    return {"status": "done", "answer": result["messages"][-1].content}


class ApproveRequest(BaseModel):
    thread_id: str
    approved: bool


@app.post("/approve")
async def approve(req: ApproveRequest):
    config = {"configurable": {
        "thread_id": req.thread_id}, "recursion_limit": 10}
    result = await app.state.graph.ainvoke(Command(resume=req.approved), config=config)
    return {"status": "done", "answer": result["messages"][-1].content}
