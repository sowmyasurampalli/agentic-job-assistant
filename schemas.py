from typing import TypedDict, List, Optional

class AgentState(TypedDict):
    resume_text: str
    jd_text: str

    resume_analysis: dict
    jd_analysis: dict

    match_score: int

    rewritten_resume: Optional[str]

    critic_score: Optional[int]
    critic_feedback: Optional[List[str]]

    iteration: int
