"""One-time setup: run with `uv run --no-project setup.py`."""

import os
from pathlib import Path
import shutil
import subprocess
import sys


def main() -> int:
    script_path = Path(__file__).resolve()
    root = script_path.parent
    uv = shutil.which("uv")
    if uv is None:
        print(
            "Error: uv is required. Install it from "
            "https://docs.astral.sh/uv/getting-started/installation/",
            file=sys.stderr,
        )
        return 1

    # The existing pyproject.toml defines the project dependencies, so just "uv sync"
    # works here
    result = subprocess.run([uv, "sync"], cwd=root, check=False)
    if result.returncode != 0:
        return result.returncode

    # .gitkeeps removal
    for directory, subdirectories, filenames in os.walk(root):
        subdirectories[:] = [
            name for name in subdirectories if name not in {".git", ".venv"}
        ]
        if ".gitkeep" in filenames:
            (Path(directory) / ".gitkeep").unlink()

    # Delete after script works
    script_path.unlink()
    print("Setup complete. Run Python commands with uv run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
