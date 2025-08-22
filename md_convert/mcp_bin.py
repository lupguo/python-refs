#!/usr/bin/env python3
import sys
import json
import base64
from pathlib import Path
from mcp import MCPServer, tool
import subprocess
import tempfile


# Markdown 转 PDF
@tool
def convert_to_pdf(markdown: str) -> str:
    with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp_md:
        tmp_md.write(markdown.encode("utf-8"))
        tmp_md.flush()
        tmp_pdf_path = tmp_md.name.replace(".md", ".pdf")
        # 使用 pandoc 转换
        subprocess.run(["pandoc", tmp_md.name, "-o", tmp_pdf_path], check=True)
    # 读取文件并 base64 返回
    with open(tmp_pdf_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    Path(tmp_md.name).unlink(missing_ok=True)
    Path(tmp_pdf_path).unlink(missing_ok=True)
    return encoded


# Markdown 转 Word
@tool
def convert_to_docx(markdown: str) -> str:
    with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp_md:
        tmp_md.write(markdown.encode("utf-8"))
        tmp_md.flush()
        tmp_docx_path = tmp_md.name.replace(".md", ".docx")
        subprocess.run(["pandoc", tmp_md.name, "-o", tmp_docx_path], check=True)
    with open(tmp_docx_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    Path(tmp_md.name).unlink(missing_ok=True)
    Path(tmp_docx_path).unlink(missing_ok=True)
    return encoded


if __name__ == "__main__":
    # 默认 MCP stdio 模式
    server = MCPServer()
    server.serve()
