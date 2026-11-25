import os

import psycopg
from psycopg.rows import dict_row
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.postgres import PostgresSaver

from agents.project3_agent import builder   # same graph definition for both pods

DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:agent@localhost:5432/agent")


def make_pod():
    # each call = one replica: its own connection, its own checkpointer, its own graph
    conn = psycopg.connect(DB_URL, autocommit=True, prepare_threshold=0, row_factory=dict_row)
    saver = PostgresSaver(conn)
    saver.setup()
    return builder.compile(checkpointer=saver)


pod_a = make_pod()
pod_b = make_pod()
THREAD = {"configurable": {"thread_id": "pods"}, "recursion_limit": 10}

# pod A handles turn 1
pod_a.invoke({"messages": [HumanMessage("My ticker is YNXT.")]}, config=THREAD)
print("pod A: saved", len(pod_a.get_state(THREAD).values["messages"]), "messages")

# pod B handles turn 2 - same thread_id, different pod
result = pod_b.invoke({"messages": [HumanMessage("What is my ticker? Just the symbol.")]}, config=THREAD)
print("pod B:", result["messages"][-1].content)