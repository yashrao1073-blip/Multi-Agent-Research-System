from langgraph.graph import END, START, StateGraph

from agents.analysis import analysis_agent
from agents.report import report_agent
from agents.research import research_agent
from agents.verification import verification_agent
from state import ResearchState


def route(state):
    if state.get("approved") or state.get("attempts", 0) >= 3:
        return "report"
    return "research"


builder = StateGraph(ResearchState)
builder.add_node("research", research_agent)
builder.add_node("analysis", analysis_agent)
builder.add_node("verify", verification_agent)
builder.add_node("report", report_agent)
builder.add_edge(START, "research")
builder.add_edge("research", "analysis")
builder.add_edge("analysis", "verify")
builder.add_conditional_edges("verify", route, {"research": "research", "report": "report"})
builder.add_edge("report", END)

graph = builder.compile()
