# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

`app_starter` is an MCP (Model Context Protocol) server workspace for building document tools. The server exposes tools to AI assistants via the FastMCP framework. All commands below are run from this directory (`app_starter/`).

## Setup and Running

```bash
# Create virtual environment and install in development mode
uv venv
.venv\Scripts\activate
uv pip install -e .

# Start the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_pdf
```

`uv.lock` is committed — run `uv lock` and commit the updated lockfile whenever dependencies change in `pyproject.toml`.

## Architecture

- **`main.py`** — Entry point. Creates a `FastMCP` instance, imports tool functions from `tools/`, registers them with `mcp.tool()`, and calls `mcp.run()`.
- **`tools/`** — Pure Python functions that implement tool logic. No MCP imports here; functions are registered in `main.py`.
- **`tests/`** — pytest tests for tool functions, with binary document fixtures under `tests/fixtures/`.

## Defining MCP Tools

Tools are plain Python functions registered with the `FastMCP` instance. Two equivalent styles:

```python
# main.py
from mcp.server.fastmcp import FastMCP
from tools.math import add
from tools.document import binary_document_to_markdown

mcp = FastMCP("docs")

# Style 1 — pass an existing function
mcp.tool()(add)

# Style 2 — decorator (preferred for functions defined inline)
@mcp.tool()
def my_inline_tool(param: str) -> str:
    """..."""
    return param

if __name__ == "__main__":
    mcp.run()
```

### Tool function conventions

Use `Field` from pydantic to describe each parameter — these descriptions are forwarded to the AI and determine how the tool is invoked:

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does"),
) -> ReturnType:
    """One-line summary.

    Detailed explanation of functionality.

    When to use:
    - ...

    When NOT to use:
    - ...

    Examples:
    >>> my_tool("foo", 1)
    "bar"
    """
    # implementation
```

The docstring structure should follow this order:
1. One-line summary (first line)
2. Expanded explanation
3. When to use / when not to use
4. Concrete input/output examples

See `tools/math.py` for a complete minimal example and `tools/document.py` for wrapping a third-party library as a tool.
