import importlib.util
from pathlib import Path

import pytest


@pytest.fixture
def sol(request):
    """The solution.py next to the requesting test file (each day has its own)."""
    path = Path(request.fspath).parent / "solution.py"
    spec = importlib.util.spec_from_file_location(f"sol_{path.parent.name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
