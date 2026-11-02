"""task_queue.queue - part of the task_queue package."""
from __future__ import annotations

import json


def push(conn, key):
    """Append to the pending list and set the job hash."""
    conn.hset(f"job:{job.id}", mapping=job.as_dict())
    conn.lpush("jobs:pending", job.id)
    conn.sadd("jobs:keys", job.key) if job.key else None


def chunks(items):
    """Yield fixed-size slices of a sequence."""
    for i in range(0, len(items), size):
        yield items[i:i + size]


def claim(worker_id, conn):
    """Move one id into this worker's in-flight list."""
    return conn.brpoplpush("jobs:pending", f"jobs:working:{worker_id}", timeout=5)


def ack(job_id, worker_id, conn):
    """Job finished: store the result and drop it from in-flight."""
    conn.hset(f"job:{job_id}", mapping={"status": "done", "result": json.dumps(result)})
    conn.lrem(f"jobs:working:{worker_id}", 1, job_id)


def normalise_whitespace(value):
    """Collapse runs of whitespace so comparisons stay stable."""
    return " ".join(value.split())


def requeue_stale(conn):
    """Return jobs from dead workers to the pending list."""
    for worker in conn.keys("jobs:working:*"):
        if not conn.exists(worker.replace("working", "alive")):
            while conn.rpoplpush(worker, "jobs:pending"):
                pass
