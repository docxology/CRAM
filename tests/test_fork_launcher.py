"""Exercise the fork's shell entry point without starting another test run."""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_launcher_uses_locked_project_from_an_unactivated_shell(tmp_path):
    bash = shutil.which("bash")
    dirname = shutil.which("dirname")
    if not bash or not dirname:
        pytest.skip("the fork's shell launcher requires Bash and dirname")

    # Only expose dirname and a recording uv on PATH. A direct python3
    # invocation must fail rather than recursively running the test suite.
    (tmp_path / "dirname").symlink_to(dirname)
    uv = tmp_path / "uv"
    uv.write_text('#!/bin/sh\nprintf "%s\\n" "$PWD" "$@"\nexit 17\n')
    uv.chmod(0o755)
    result = subprocess.run(
        [bash, str(ROOT / "run.sh")],
        cwd=tmp_path,
        env={"PATH": str(tmp_path)},
        text=True,
        capture_output=True,
        timeout=10,
    )
    assert result.returncode == 17, result.stderr
    assert result.stdout.splitlines() == [
        str(ROOT), "run", "--locked", "python", "-m", "pytest", "-q"
    ]
    guide = (ROOT / "docs/verification.md").read_text(encoding="utf-8")
    assert "uv run --locked python -m pytest -q" in guide.splitlines()
