
from langgraph.graph import StateGraph, START, END

from state import LogiShieldState
from agents.supervisor import supervisor


def run_supervisor(state):
    return supervisor(state)


builder = StateGraph(LogiShieldState)

builder.add_node("supervisor", run_supervisor)

builder.add_edge(START, "supervisor")
builder.add_edge("supervisor", END)

logishield_graph = builder.compile()
