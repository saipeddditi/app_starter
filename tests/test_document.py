import os
import shutil
import pytest
from tools.document import binary_document_to_markdown, document_path_to_markdown


class TestBinaryDocumentToMarkdown:
    # Define fixture paths
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_fixture_files_exist(self):
        """Verify test fixtures exist."""
        assert os.path.exists(self.DOCX_FIXTURE), (
            f"DOCX fixture not found at {self.DOCX_FIXTURE}"
        )
        assert os.path.exists(self.PDF_FIXTURE), (
            f"PDF fixture not found at {self.PDF_FIXTURE}"
        )

    def test_binary_document_to_markdown_with_docx(self):
        """Test converting a DOCX document to markdown."""
        # Read binary content from the fixture
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_data = f.read()

        # Call function
        result = binary_document_to_markdown(docx_data, "docx")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result

    def test_binary_document_to_markdown_with_pdf(self):
        """Test converting a PDF document to markdown."""
        # Read binary content from the fixture
        with open(self.PDF_FIXTURE, "rb") as f:
            pdf_data = f.read()

        # Call function
        result = binary_document_to_markdown(pdf_data, "pdf")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result


class TestDocumentPathToMarkdown:
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_docx_path_returns_markdown(self):
        """Test that a valid .docx path returns non-empty markdown."""
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    def test_pdf_path_returns_markdown(self):
        """Test that a valid .pdf path returns non-empty markdown."""
        result = document_path_to_markdown(self.PDF_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    def test_missing_file_raises_file_not_found(self):
        """Test that a non-existent path raises FileNotFoundError."""
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown("/nonexistent/path/file.pdf")

    def test_unsupported_extension_raises_value_error(self):
        """Test that an unsupported file extension raises ValueError."""
        with pytest.raises(ValueError):
            document_path_to_markdown(os.path.join(self.FIXTURES_DIR, "file.txt"))

    def test_pdf_content_correctness(self):
        """Test that PDF content is faithfully converted."""
        result = document_path_to_markdown(self.PDF_FIXTURE)
        assert "Model Context Protocol" in result

    def test_docx_content_correctness(self):
        """Test that DOCX content is faithfully converted."""
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        assert "Model Context Protocol" in result

    def test_uppercase_pdf_extension(self, tmp_path: str) -> None:
        """Test that .PDF (uppercase) is accepted."""
        dest = os.path.join(tmp_path, "mcp_docs.PDF")
        shutil.copy(self.PDF_FIXTURE, dest)
        result = document_path_to_markdown(dest)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_uppercase_docx_extension(self, tmp_path: str) -> None:
        """Test that .DOCX (uppercase) is accepted."""
        dest = os.path.join(tmp_path, "mcp_docs.DOCX")
        shutil.copy(self.DOCX_FIXTURE, dest)
        result = document_path_to_markdown(dest)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_no_extension_raises_value_error(self, tmp_path: str) -> None:
        """Test that a file with no extension raises ValueError."""
        f = os.path.join(tmp_path, "document")
        open(f, "wb").close()
        with pytest.raises(ValueError):
            document_path_to_markdown(f)

    def test_relative_path(self) -> None:
        """Test that a relative path resolves correctly (CWD must be app_starter/)."""
        result = document_path_to_markdown("tests/fixtures/mcp_docs.pdf")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_empty_file_raises(self, tmp_path: str) -> None:
        """Test that an empty file with a valid extension raises an error."""
        f = os.path.join(tmp_path, "empty.pdf")
        open(f, "wb").close()
        with pytest.raises(Exception):
            document_path_to_markdown(f)

    def test_corrupt_pdf_returns_raw_text(self, tmp_path: str) -> None:
        """markitdown silently falls back to raw text for corrupt PDFs rather than raising."""
        f = os.path.join(tmp_path, "corrupt.pdf")
        with open(f, "wb") as fh:
            fh.write(b"this is not a valid pdf")
        result = document_path_to_markdown(f)
        assert isinstance(result, str)
        assert len(result) > 0
