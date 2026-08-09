"""Tests for PrintBridge configuration."""

import os

import pytest

from printbridge import __version__
from printbridge.config import PrintBridgeConfig


def test_config_defaults():
    config = PrintBridgeConfig()
    assert config.port == 9120
    assert config.footer_text == "PrintBridge"
    assert config.tray_name == "PrintBridge"
    assert "http://localhost:*" in config.cors_origins


def test_config_env_override(monkeypatch):
    monkeypatch.setenv("PRINTBRIDGE_PORT", "8080")
    monkeypatch.setenv("PRINTBRIDGE_FOOTER", "MyApp")
    monkeypatch.setenv("PRINTBRIDGE_TRAY_NAME", "MyApp")
    config = PrintBridgeConfig.load()
    assert config.port == 8080
    assert config.footer_text == "MyApp"
    assert config.tray_name == "MyApp"


def test_config_log_path():
    config = PrintBridgeConfig()
    assert ".printbridge" in str(config.log_path)


def test_version_flag_prints_package_version(capsys):
    from agent import parse_args

    with pytest.raises(SystemExit) as exc:
        parse_args(["--version"])

    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == f"PrintBridge {__version__}"
