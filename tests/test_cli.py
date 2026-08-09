"""Tests for the PrintBridge command-line interface."""

import pytest

from printbridge import __version__


def test_version_flag_prints_package_version(capsys):
    from agent import parse_args

    with pytest.raises(SystemExit) as exc:
        parse_args(["--version"])

    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == f"PrintBridge {__version__}"
