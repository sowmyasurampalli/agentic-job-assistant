from typing import Dict
from io import BytesIO
from pypdf import PdfReader
import docx

from workflows.langgraph_flow import job_graph


async def run_graph(resume_file, jd_file) -> Dict:

    # ----- extract resume text -----
    resume_bytes = await resume_file.read()
    name = resume_file.filename.lower()

    if name.endswith(".pdf"):
        reader = PdfReader(BytesIO(resume_bytes))
        resume_text = "".join(p.extract_text() or "" for p in reader.pages)
    elif name.endswith(".docx"):
        doc = docx.Document(resume_file.file)
        resume_text = "\n".join(p.text for p in doc.paragraphs)
    else:
        resume_text = resume_bytes.decode(errors="ignore")

    # ----- extract JD text -----
    jd_bytes = await jd_file.read()
    jd_name = jd_file.filename.lower()

    if jd_name.endswith(".pdf"):
        reader = PdfReader(BytesIO(jd_bytes))
        jd_text = "".join(p.extract_text() or "" for p in reader.pages)
    elif jd_name.endswith(".docx"):
        doc = docx.Document(jd_file.file)
        jd_text = "\n".join(p.text for p in doc.paragraphs)
    else:
        jd_text = jd_bytes.decode(errors="ignore")

    # ----- invoke graph -----

    initial_state = {
        "resume_text": resume_text,
        "jd_text": jd_text,
        "rewritten_resume": None,
        "cover_letter": None,
    }

    result = job_graph.invoke(initial_state)

    return result
