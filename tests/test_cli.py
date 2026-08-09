import subprocess
import sys
from pathlib import Path

from printbridge import __version__


def test_version_flag() -> None:
    result = subprocess.run(
        [sys.executable, str(Path(__file__).parents[1] / "agent.py"), "--version"],
        capture_output=True,
        check=True,
        text=True,
    )

    assert result.stdout == f"PrintBridge {__version__}\n"
