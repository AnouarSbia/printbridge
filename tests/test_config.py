"""Tests for PrintBridge configuration."""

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


def test_config_cli_port_overrides_env(monkeypatch):
    """CLI --port beats PRINTBRIDGE_PORT (CLI > env > config > default)."""
    monkeypatch.setenv("PRINTBRIDGE_PORT", "8080")
    config = PrintBridgeConfig.load(port=9121)
    assert config.port == 9121


def test_config_cli_port_overrides_default():
    config = PrintBridgeConfig.load(port=9121)
    assert config.port == 9121


def test_config_log_path():
    config = PrintBridgeConfig()
    assert ".printbridge" in str(config.log_path)


def test_version_flag_prints_and_exits():
    from agent import parse_args

    with pytest.raises(SystemExit) as exc:
        parse_args(["--version"])
    assert exc.value.code == 0


def test_version_string_uses_package_version(capsys):
    from agent import parse_args

    with pytest.raises(SystemExit):
        parse_args(["--version"])
    out = capsys.readouterr().out.strip()
    assert out == f"PrintBridge {__version__}"


def test_parse_args_port():
    from agent import parse_args

    args = parse_args(["--port", "9121"])
    assert args.port == 9121


def test_parse_args_default_port_is_none():
    from agent import parse_args

    args = parse_args([])
    assert args.port is None
