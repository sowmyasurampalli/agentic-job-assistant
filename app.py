from fastapi import FastAPI, UploadFile, File
from workflows.job_application_graph import run_graph
import traceback

app = FastAPI()

@app.post("/apply")
async def apply(
    resume: UploadFile = File(...),
    jd: UploadFile = File(...)
):
    try:
        return await run_graph(resume, jd)
    except Exception as e:
        print("🔥 ERROR IN /apply:")
        traceback.print_exc()
        return {"error": str(e)}
