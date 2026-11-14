from task_queue.queue import push, claim, ack


def test_push_smoke():
    assert callable(push)


def test_claim_smoke():
    assert callable(claim)

