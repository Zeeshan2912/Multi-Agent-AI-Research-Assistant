from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from .pipeline import Pipeline

app = FastAPI(title="Multi-Agent AI Research Assistant", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

pipeline = Pipeline()

class ResearchRequest(BaseModel):
    query: str
    mode: str = "full"  # quick or full

_jobs = {}

@app.post("/run_pipeline")
def run_pipeline(req: ResearchRequest):
    try:
        result = pipeline.run(req.query, mode=req.mode)
        job_id = result.get("job_id")
        _jobs[job_id] = result
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/result/{job_id}")
def get_result(job_id: str):
    if job_id not in _jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    return _jobs[job_id]
