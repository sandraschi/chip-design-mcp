"""`python -m chip_design_mcp`: stdio MCP by default (the .mcpb bundle).

With no command-line arguments the mode comes from the environment:
MCP_TRANSPORT=http serves HTTP, on MCP_PORT when set. Explicit arguments
(`--mode`, `--port`, ...) are passed through to server.main unchanged.
"""

import os
import sys
from collections.abc import Mapping


def default_argv(environ: Mapping[str, str]) -> list[str]:
    transport = environ.get("MCP_TRANSPORT", "stdio").lower()
    argv = ["--mode", "http" if transport in ("http", "streamable", "streamable-http") else "stdio"]
    if environ.get("MCP_PORT"):
        argv += ["--port", environ["MCP_PORT"]]
    return argv


if __name__ == "__main__":
    from chip_design_mcp.server import main

    if len(sys.argv) == 1:
        sys.argv += default_argv(os.environ)
    main()
