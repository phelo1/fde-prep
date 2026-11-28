import importlib.util
import sys
from pathlib import Path

import pytest


@pytest.fixture
def sol(request):
    """The solution.py next to the requesting test file (each day has its own)."""
    path = Path(request.fspath).parent / "solution.py"
    name = f"sol_{path.parent.name}"
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod  # dataclasses and pickling look the module up here
    spec.loader.exec_module(mod)
    return mod
