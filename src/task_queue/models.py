"""task_queue.models - part of the task_queue package."""
from __future__ import annotations

from uuid import uuid4


class Job:
    """A queued job and where it got to."""
    id: str
    kind: str
    payload: dict
    key: str | None = None
    status: str = "queued"
    attempts: int = 0
    result: dict | None = None


def new_job():
    """Build a job with a fresh id and created-at timestamp."""
    return Job(id=uuid4().hex, kind=kind, payload=payload, key=key)
