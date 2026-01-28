import json
from langchain_groq import ChatGroq
from config import GROQ_API_KEY, MODEL_NAME

llm = ChatGroq(
    model_name=MODEL_NAME,
    api_key=GROQ_API_KEY
)

# ---------- Resume Analyzer ----------
def analyze_resume(resume_text: str) -> dict:
    prompt = f"""
You are a strict JSON API.

Return ONLY valid JSON.
No markdown.
No explanation.
No backticks.

Schema:

{{
  "skills": [],
  "domains": [],
  "years_experience": "",
  "achievements": []
}}

Resume:
{resume_text}
"""

    response = llm.invoke(prompt)

    print("🔍 RAW RESUME OUTPUT:\n", response.content)

    return json.loads(response.content)



# ---------- JD Analyzer ----------
def analyze_jd(jd_text: str) -> dict:
    prompt = f"""
You are a strict JSON API.

Return ONLY valid JSON.
No markdown.
No explanation.
No backticks.

Schema:

{{
  "required_skills": [],
  "responsibilities": [],
  "keywords": [],
  "seniority": ""
}}

Job Description:
{jd_text}
"""

    response = llm.invoke(prompt)

    print("🔍 RAW JD OUTPUT:\n", response.content)

    return json.loads(response.content)



# ---------- Matching Agent ----------
def match_resume_to_jd(resume_json: dict, jd_json: dict) -> dict:

    resume_skills = set(s.lower() for s in resume_json.get("skills", []))
    jd_skills = set(s.lower() for s in jd_json.get("required_skills", []))

    overlap = resume_skills.intersection(jd_skills)

    score = int(len(overlap) / max(len(jd_skills), 1) * 100)

    gaps = list(jd_skills - resume_skills)

    return {
        "match_score": score,
        "matched_skills": list(overlap),
        "missing_skills": gaps
    }
