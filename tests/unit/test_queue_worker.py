"""Guards against the ARQ worker failing to start because of a broken import."""

import pytest


@pytest.mark.unit
def test_worker_settings_load_and_register_jobs() -> None:
    from core.queue.worker import WorkerSettings

    names = {f.__name__ for f in WorkerSettings.functions}
    assert {"send_email_job", "process_analytics_event", "evaluate_recipient_job"} <= names
