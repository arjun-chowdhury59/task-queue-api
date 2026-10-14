from task_queue.settings import Settings


def test_Settings_smoke():
    assert callable(Settings)

