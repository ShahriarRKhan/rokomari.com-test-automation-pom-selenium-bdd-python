"""Run the complete Rokomari Selenium test project."""

from __future__ import annotations

import subprocess
import sys
import importlib.util
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent


def main() -> int:
    """Run pytest from the project root and return its exit status."""
    if importlib.util.find_spec("pytest") is None:
        print(
            "pytest is not installed for this Python interpreter. "
            "Run: python -m pip install -r requirements.txt",
            file=sys.stderr,
        )
        return 2

    pytest_command = [sys.executable, "-m", "pytest", *sys.argv[1:]]
    completed = subprocess.run(pytest_command, cwd=PROJECT_ROOT, check=False)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
