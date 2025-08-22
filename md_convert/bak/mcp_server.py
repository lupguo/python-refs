import subprocess
import tempfile
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Markdown Converter")

@mcp.tool()
def convert_to_pdf(markdown: str) -> bytes:
    """将 Markdown 转换为 PDF，返回字节流"""
    with tempfile.TemporaryDirectory() as tmpdir:
        md_file = Path(tmpdir) / "input.md"
        pdf_file = Path(tmpdir) / "output.pdf"
        md_file.write_text(markdown, encoding="utf-8")

        subprocess.run(
            ["pandoc", str(md_file), "-o", str(pdf_file), "--pdf-engine=xelatex"],
            check=True
        )
        return pdf_file.read_bytes()

@mcp.tool()
def convert_to_docx(markdown: str) -> bytes:
    """将 Markdown 转换为 Word（.docx），返回字节流"""
    with tempfile.TemporaryDirectory() as tmpdir:
        md_file = Path(tmpdir) / "input.md"
        docx_file = Path(tmpdir) / "output.docx"
        md_file.write_text(markdown, encoding="utf-8")

        subprocess.run(
            ["pandoc", str(md_file), "-o", str(docx_file)],
            check=True
        )
        return docx_file.read_bytes()

if __name__ == "__main__":
    mcp.run()
