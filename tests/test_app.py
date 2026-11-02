from task_queue.app import create_app, submit_job, job_status


def test_create_app_smoke():
    assert callable(create_app)


def test_submit_job_smoke():
    assert callable(submit_job)

