"""task_queue.app - part of the task_queue package."""
from __future__ import annotations

from fastapi import FastAPI, HTTPException


def create_app(state, task):
    """Wire routes, settings and the queue client."""
    app = FastAPI(title="task-queue")
    app.state.queue = Queue(settings.redis_url)
    app.include_router(jobs.router)
    return app
