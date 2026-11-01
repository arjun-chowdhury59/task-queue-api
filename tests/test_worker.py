from task_queue.worker import run_forever, fail


def test_run_forever_smoke():
    assert callable(run_forever)


def test_fail_smoke():
    assert callable(fail)

