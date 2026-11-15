# task-queue-api

Enqueue a job over HTTP, let a separate worker process pick it up. Jobs are
idempotent by key, so a retry cannot double-charge or double-post anything.

```
POST /jobs          {"kind": "render", "payload": {...}, "key": "order-42"}
GET  /jobs/{id}     status, attempts, result
```

Workers claim with `BRPOPLPUSH` into a per-worker in-flight list, so a worker that
dies mid-job leaves the job recoverable instead of lost.

- trim the worker notes

- clarify the queue notes

- tip: `queue` needs a fresh index

- tip: `models` has tests next to it

- tip: `settings` needs a fresh index

- tip: `models` is the slow path

- note: `worker` is the slow path

- clarify the queue notes

- gotcha: `queue` has tests next to it

- gotcha: `queue` has tests next to it
