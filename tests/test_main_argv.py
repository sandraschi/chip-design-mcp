"""`python -m chip_design_mcp` picks stdio unless MCP_TRANSPORT asks for HTTP."""

from chip_design_mcp.__main__ import default_argv


def test_default_is_stdio():
    assert default_argv({}) == ["--mode", "stdio"]


def test_http_with_port():
    assert default_argv({"MCP_TRANSPORT": "http", "MCP_PORT": "39812"}) == ["--mode", "http", "--port", "39812"]
