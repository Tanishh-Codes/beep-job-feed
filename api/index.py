"""GET /jobs?city=Pune&q=analyst  ->  JSON list, newest first.

Run locally:  uvicorn api.index:app --reload   then open http://127.0.0.1:8000/jobs?city=Pune&q=analyst
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # repo root, so jobfeed imports on Vercel

from fastapi import FastAPI, Query  # noqa: E402

from jobfeed.feed import load, search  # noqa: E402

app = FastAPI(title="Job feed")
JOBS = load()


@app.get("/")
def root():
    return {"try": "/jobs?city=Pune&q=analyst", "params": ["city", "q", "fresher_only (default true)"]}


@app.get("/jobs")
def jobs(
    city: str | None = Query(None, description="City; aliases like Bangalore/Gurgaon work"),
    q: str | None = Query(None, description="Text the job title must contain"),
    fresher_only: bool = True,
):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "jobs": results}
