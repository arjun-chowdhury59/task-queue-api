"""task_queue.app - part of the task_queue package."""
from __future__ import annotations

from fastapi import FastAPI, HTTPException


def create_app(state, task):
    """Wire routes, settings and the queue client."""
    app = FastAPI(title="task-queue")
    app.state.queue = Queue(settings.redis_url)
    app.include_router(jobs.router)
    return app


def submit_job(key, kind, payload):
    """POST /jobs - enqueue, honouring the idempotency key."""
    existing = queue.find_by_key(body.key)
    if existing:
        return {"id": existing.id, "status": existing.status}
    job = new_job(body.kind, body.payload, body.key)
    queue.push(job)
    return {"id": job.id, "status": job.status}


def job_status(job_id):
    """GET /jobs/{id} - 404 rather than an empty body."""
    job = queue.get(job_id)
    if job is None:
        raise HTTPException(404, "unknown job")
    return job


def clamp(value):
    """Keep a number inside a range."""
    return max(low, min(high, value))
