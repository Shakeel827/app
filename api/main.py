# api/main.py
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import database

app = FastAPI(title="Jobs API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Jobs API is running!"}


def serialize_job(row):
    return {
        "id": row[0],
        "title": row[1],
        "company": row[2],
        "location": row[3],
        "job_type": row[4],
        "description": row[5],
        "application_link": row[6],
        "created_at": row[7],
    }


@app.get("/jobs")
def get_jobs():
    try:
        rows = database.get_all_jobs()
        return {"jobs": [serialize_job(row) for row in rows]}
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to retrieve jobs") from exc


@app.get("/jobs/{job_id}")
def get_job(job_id: int):
    try:
        job = next((row for row in database.get_all_jobs() if row[0] == job_id), None)
        if job is None:
            raise HTTPException(status_code=404, detail="Job not found")
        return serialize_job(job)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to retrieve job") from exc


@app.get("/jobs/search")
def search_jobs(
    title: str | None = Query(default=None),
    company: str | None = Query(default=None),
    location: str | None = Query(default=None),
    job_type: str | None = Query(default=None),
):
    try:
        rows = database.get_all_jobs()
        filtered = []
        for row in rows:
            if title and title.lower() not in (row[1] or "").lower():
                continue
            if company and company.lower() not in (row[2] or "").lower():
                continue
            if location and location.lower() not in (row[3] or "").lower():
                continue
            if job_type and job_type.lower() not in (row[4] or "").lower():
                continue
            filtered.append(serialize_job(row))
        return {"jobs": filtered}
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to search jobs") from exc
