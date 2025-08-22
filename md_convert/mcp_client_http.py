import asyncio
import base64
import requests
from pathlib import Path
import json
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client


# --------------------------
# MCP stdio 调用
# --------------------------
async def call_mcp(markdown: str):
    async with stdio_client(["python", "mcp_server.py", "--mode", "mcp"]) as (read, write):
        session = ClientSession(read, write)
        await session.start()

        # 转 PDF
        pdf_result = await session.call_tool("convert_to_pdf", {"markdown": markdown})
        pdf_bytes = pdf_result["content"]["data"]
        Path("mcp_output.pdf").write_bytes(pdf_bytes)
        print("✅ MCP PDF 已保存: mcp_output.pdf")

        # 转 DOCX
        docx_result = await session.call_tool("convert_to_docx", {"markdown": markdown})
        docx_bytes = docx_result["content"]["data"]
        Path("mcp_output.docx").write_bytes(docx_bytes)
        print("✅ MCP Word 已保存: mcp_output.docx")

        await session.close()


# --------------------------
# HTTP 调用
# --------------------------
def call_http(markdown: str, base_url="http://localhost:8080"):
    # PDF
    r = requests.post(f"{base_url}/convert/pdf", json={"markdown": markdown})
    r.raise_for_status()
    pdf_bytes = bytes.fromhex(r.json()["pdf_base64"])
    Path("http_output.pdf").write_bytes(pdf_bytes)
    print("✅ HTTP PDF 已保存: http_output.pdf")

    # DOCX
    r = requests.post(f"{base_url}/convert/docx", json={"markdown": markdown})
    r.raise_for_status()
    docx_bytes = bytes.fromhex(r.json()["docx_base64"])
    Path("http_output.docx").write_bytes(docx_bytes)
    print("✅ HTTP Word 已保存: http_output.docx")


# --------------------------
# 主入口
# --------------------------
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["mcp", "http"], default="mcp",
                        help="运行模式: mcp=调用 MCP stdio, http=调用 HTTP API")
    parser.add_argument("--http-url", default="http://localhost:8081",
                        help="HTTP 服务 URL")
    parser.add_argument("--file", help="要转换的 Markdown 文件路径")
    args = parser.parse_args()

    # 读取 Markdown 内容
    if args.file:
        markdown_text = Path(args.file).read_text(encoding="utf-8")
    else:
        markdown_text = "# 测试文档\n\n这是一个 **Markdown 转 PDF/Word** 测试。"

    if args.mode == "mcp":
        asyncio.run(call_mcp(markdown_text))
    else:
        call_http(markdown_text, args.http_url)
