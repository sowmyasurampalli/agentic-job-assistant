from typing import TypedDict, Optional
from langgraph.graph import StateGraph, END

from agents.groq_agents import analyze_resume, analyze_jd, match_resume_to_jd
from agents.rewrite_agents import rewrite_resume, generate_cover_letter


# -------- STATE OBJECT ---------

class JobAgentState(TypedDict):
    resume_text: str
    jd_text: str
    resume_analysis: dict
    jd_analysis: dict
    match: dict
    rewritten_resume: Optional[str]
    cover_letter: Optional[str]


# -------- GRAPH NODES ----------

def resume_analysis_node(state: JobAgentState):
    return {"resume_analysis": analyze_resume(state["resume_text"])}


def jd_analysis_node(state: JobAgentState):
    return {"jd_analysis": analyze_jd(state["jd_text"])}


def match_node(state: JobAgentState):
    return {
        "match": match_resume_to_jd(
            state["resume_analysis"],
            state["jd_analysis"]
        )
    }


def rewrite_node(state: JobAgentState):
    rewritten = rewrite_resume(state["resume_text"], state["jd_text"])
    return {"rewritten_resume": rewritten}


def cover_letter_node(state: JobAgentState):
    letter = generate_cover_letter(state["resume_text"], state["jd_text"])
    return {"cover_letter": letter}


# -------- CONDITIONAL ROUTER --------

def route_after_match(state: JobAgentState):

    score = state["match"]["match_score"]

    if score < 70:
        return "rewrite"

    return "cover"


# -------- BUILD GRAPH ---------

builder = StateGraph(JobAgentState)

builder.add_node("resume_analysis", resume_analysis_node)
builder.add_node("jd_analysis", jd_analysis_node)
builder.add_node("match", match_node)
builder.add_node("rewrite", rewrite_node)
builder.add_node("cover", cover_letter_node)

builder.set_entry_point("resume_analysis")

builder.add_edge("resume_analysis", "jd_analysis")
builder.add_edge("jd_analysis", "match")

builder.add_conditional_edges(
    "match",
    route_after_match,
    {
        "rewrite": "rewrite",
        "cover": "cover",
    },
)

builder.add_edge("rewrite", "cover")
builder.add_edge("cover", END)

job_graph = builder.compile()
