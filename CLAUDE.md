# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

`app_starter` is an MCP (Model Context Protocol) server workspace for building document tools. The server exposes tools to AI assistants via the FastMCP framework. All commands below are run from this directory (`app_starter/`).

## Setup and Running

```bash
# Create and activate virtual environment
uv venv
source .venv/bin/activate   # Linux/macOS
# .venv\Scripts\activate    # Windows

# Install in development mode
uv pip install -e .

# Start the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_pdf
```

## Architecture

- **`main.py`** — Entry point. Creates a `FastMCP` instance, imports tool functions from `tools/`, registers them with `mcp.tool()`, and calls `mcp.run()`.
- **`tools/`** — Pure Python functions that implement tool logic. No MCP imports here; functions are registered in `main.py`.
- **`tests/`** — pytest tests for tool functions, with binary document fixtures under `tests/fixtures/`.

## Defining MCP Tools

Tools are plain Python functions registered with the `FastMCP` instance:

```python
# main.py
from mcp.server.fastmcp import FastMCP
from tools.math import add

mcp = FastMCP("docs")
mcp.tool()(add)          # register by passing the function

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

See `tools/math.py` for a complete minimal example, and `tools/document.py` for how to wrap a third-party library (`markitdown`) as a tool.

### Key dependency

`markitdown[docx,pdf]` handles binary-to-markdown conversion for `.docx` and `.pdf` files. Pass binary data as `bytes` along with a `file_type` string (`"docx"` or `"pdf"`).
