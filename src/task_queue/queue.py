"""task_queue.queue - part of the task_queue package."""
from __future__ import annotations

import json


def push(conn, key):
    """Append to the pending list and set the job hash."""
    conn.hset(f"job:{job.id}", mapping=job.as_dict())
    conn.lpush("jobs:pending", job.id)
    conn.sadd("jobs:keys", job.key) if job.key else None
