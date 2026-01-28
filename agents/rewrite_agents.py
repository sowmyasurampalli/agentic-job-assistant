from langchain_groq import ChatGroq
from config import GROQ_API_KEY, MODEL_NAME

llm = ChatGroq(model_name=MODEL_NAME, api_key=GROQ_API_KEY)


def rewrite_resume(resume_text: str, jd_text: str) -> str:
    prompt = f"""
You are an ATS optimization agent.

Rewrite the resume bullets to better match this job description.

Job Description:
{jd_text}

Resume:
{resume_text}

Return improved bullet points only.
"""
    return llm.invoke(prompt).content


def generate_cover_letter(resume_text: str, jd_text: str) -> str:
    prompt = f"""
You are a cover-letter writing agent.

Generate a 3-paragraph tailored cover letter.

Resume:
{resume_text}

Job Description:
{jd_text}
"""
    return llm.invoke(prompt).content
