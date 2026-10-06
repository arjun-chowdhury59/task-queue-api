"""task_queue.settings - part of the task_queue package."""
from __future__ import annotations

import os


class Settings:
    """Env-backed settings with sane local defaults."""
    redis_url: str = "redis://localhost:6379/0"
    max_attempts: int = 3
    job_timeout: int = 300

    def from_env(cls) -> "Settings":
        return cls(**{k: os.environ[k.upper()] for k in cls.model_fields if k.upper() in os.environ})
