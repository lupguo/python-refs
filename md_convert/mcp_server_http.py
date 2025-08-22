import argparse
import subprocess
import tempfile
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP


# -------------------------
# 核心转换函数（共用）
# -------------------------
def run_pandoc(markdown: str, output_format: str) -> bytes:
    with tempfile.TemporaryDirectory() as tmpdir:
        md_file = Path(tmpdir) / "input.md"
        out_file = Path(tmpdir) / f"output.{output_format}"

        md_file.write_text(markdown, encoding="utf-8")

        cmd = ["pandoc", str(md_file), "-o", str(out_file)]
        if output_format == "pdf":
            cmd += ["--pdf-engine=xelatex"]
        print(f"running cmd:{cmd}")
        subprocess.run(cmd, check=True)
        return out_file.read_bytes()


# -------------------------
# MCP Server 模式（stdio）
# -------------------------
mcp = FastMCP("Markdown Converter")


@mcp.tool()
def convert_to_pdf(markdown: str) -> bytes:
    """将 Markdown 转换为 PDF，返回二进制字节流"""
    return run_pandoc(markdown, "pdf")


@mcp.tool()
def convert_to_docx(markdown: str) -> bytes:
    """将 Markdown 转换为 Word (DOCX)，返回二进制字节流"""
    return run_pandoc(markdown, "docx")


# -------------------------
# HTTP API 模式（FastAPI）
# -------------------------
app = FastAPI()


@app.post("/convert/pdf")
async def http_convert_pdf(data: dict):
    markdown = data.get("markdown", "")
    pdf_bytes = run_pandoc(markdown, "pdf")
    return {"pdf_base64": pdf_bytes.hex()}


@app.post("/convert/docx")
async def http_convert_docx(data: dict):
    markdown = data.get("markdown", "")
    docx_bytes = run_pandoc(markdown, "docx")
    return {"docx_base64": docx_bytes.hex()}


# -------------------------
# 启动入口
# -------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["mcp", "http"], default="mcp",
                        help="运行模式: mcp=stdio MCP server, http=FastAPI server")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8081)
    args = parser.parse_args()

    print("mode select:", args.mode)
    if args.mode == "mcp":
        # MCP stdio 模式
        mcp.run()
    else:
        print(f"运行模式:{args.mode}")
        uvicorn.run(app, host=args.host, port=args.port)
