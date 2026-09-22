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
