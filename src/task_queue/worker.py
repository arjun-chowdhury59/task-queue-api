"""task_queue.worker - part of the task_queue package."""
from __future__ import annotations



def run_forever(worker_id, kind, payload):
    """Claim, run, ack - with backoff on failure."""
    while True:
        job_id = queue.claim(worker_id)
        if not job_id:
            continue
        job = queue.get(job_id)
        try:
            queue.ack(job_id, HANDLERS[job.kind](**job.payload))
        except Exception as exc:
            queue.fail(job_id, exc, max_attempts=settings.max_attempts)


def fail(job_id, worker_id, conn):
    """Count the attempt, requeue while under the limit."""
    attempts = int(conn.hget(f"job:{job_id}", "attempts") or 0) + 1
    status = "queued" if attempts < max_attempts else "failed"
    conn.hset(f"job:{job_id}", mapping={"attempts": attempts, "status": status, "error": str(exc)})
    conn.lrem(f"jobs:working:{worker_id}", 1, job_id)
    if status == "queued":
        conn.lpush("jobs:pending", job_id)


def describe(job):
    """One line for the log when a handler blows up."""
    return f"{job.kind} ({job.id}) after {job.attempts} attempts"
