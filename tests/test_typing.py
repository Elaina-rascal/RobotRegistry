"""Verify negative cases too: type hints must actually reject invalid calls."""

import subprocess
import sys
from pathlib import Path

import pytest


def test_static_type_contract() -> None:
    pytest.importorskip("mypy")
    root = Path(__file__).resolve().parents[1]
    valid = subprocess.run(
        [sys.executable, "-m", "mypy", "--no-incremental"],
        cwd=root,
        capture_output=True,
        text=True,
    )
    assert valid.returncode == 0, valid.stdout + valid.stderr

    invalid_file = root / "tests" / "typing" / "invalid.py"
    invalid = subprocess.run(
        [
            sys.executable,
            "-m",
            "mypy",
            "--no-incremental",
            "--show-error-codes",
            "--no-error-summary",
            str(invalid_file),
        ],
        cwd=root,
        capture_output=True,
        text=True,
    )
    assert invalid.returncode == 1, invalid.stdout + invalid.stderr
    expected = {
        number
        for number, line in enumerate(invalid_file.read_text().splitlines(), start=1)
        if "# EXPECT_ERROR" in line
    }
    reported = {
        int(line.split(":")[1]) for line in invalid.stdout.splitlines() if ": error:" in line
    }
    assert reported == expected, invalid.stdout + invalid.stderr
