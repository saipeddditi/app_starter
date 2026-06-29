from pathlib import Path
from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pydantic import Field

SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    path: str = Field(description="Absolute or relative path to a .pdf or .docx file"),
) -> str:
    """Convert a PDF or DOCX file to markdown by reading it from disk.

    Reads the file at the given path and returns its contents as markdown text.

    When to use:
    - When you have a local file path and need its contents as markdown.

    When NOT to use:
    - When you already have the file contents in memory as bytes — use
      binary_document_to_markdown instead.

    Examples:
    >>> document_path_to_markdown("reports/summary.pdf")
    "# Summary\\n\\n..."
    >>> document_path_to_markdown("/absolute/path/to/file.docx")
    "# Title\\n\\n..."
    """
    file_path = Path(path)

    ext = file_path.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{ext}'. Must be one of: {', '.join(SUPPORTED_EXTENSIONS)}"
        )

    if not file_path.exists():
        raise FileNotFoundError(f"No file found at path: {path}")

    binary_data = file_path.read_bytes()
    return binary_document_to_markdown(binary_data, ext.lstrip("."))
