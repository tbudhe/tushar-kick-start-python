import os
import sys

import psycopg
from psycopg.rows import dict_row
from langchain_core.messages import HumanMessage
from langgraph.checkpoint.postgres import PostgresSaver

from agents.project3_agent import builder   # same graph, tools, HITL gate - unchanged

DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:agent@localhost:5432/agent")

# the ONLY change vs project3_agent.py lines 91-92: SqliteSaver -> PostgresSaver
conn = psycopg.connect(DB_URL, autocommit=True, prepare_threshold=0, row_factory=dict_row)
checkpointer = PostgresSaver(conn)
checkpointer.setup()                 # creates its tables once = CREATE TABLE IF NOT EXISTS
graph = builder.compile(checkpointer=checkpointer)

THREAD = {"configurable": {"thread_id": "tushar-pg"}, "recursion_limit": 10}

if __name__ == "__main__":
    run = sys.argv[1]                # "1" or "2" from the command line
    text = "My ticker is YNXT." if run == "1" else "What is my ticker? Just the symbol."
    print(f"===== run {run} | {text} =====")
    graph.invoke({"messages": [HumanMessage(text)]}, config=THREAD)
    count = len(graph.get_state(THREAD).values["messages"])
    print(f"run {run}: messages in thread: {count}")