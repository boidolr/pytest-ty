import os
import sys
import tempfile

import pytest

pytest_plugins = "pytester"


def pytest_configure(config: pytest.Config) -> None:
    # Keep pytester projects outside this checkout and separate across parallel runs.
    temp_root = tempfile.TemporaryDirectory(prefix="pytest-ty-")
    config.add_cleanup(temp_root.cleanup)
    monkeypatch = pytest.MonkeyPatch()
    monkeypatch.setenv("PYTEST_DEBUG_TEMPROOT", temp_root.name)
    config.add_cleanup(monkeypatch.undo)

    # provide fallback for Windows tmp_dir implementation of `pytest`
    if pytest.version_tuple[0] in (7, "7") and sys.platform == "win32":
        if not any(os.environ.get(n) for n in ("LOGNAME", "USER", "LNAME", "USERNAME")):
            os.environ["USERNAME"] = "tester"
