from task_queue.models import Job, new_job


def test_Job_smoke():
    assert callable(Job)


def test_new_job_smoke():
    assert callable(new_job)

