import asyncio
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client


async def main():
    # 启动 server.py（以 MCP 模式）
    async with stdio_client(["python", "mcp_server.py", "--mode", "mcp"]) as (read, write):
        session = ClientSession(read, write)
        await session.start()

        # --- 测试 1: Markdown 转 PDF ---
        print("=== 调用 convert_to_pdf ===")
        result = await session.call_tool(
            "convert_to_pdf",
            {"markdown": "# Hello MCP\n\nThis is a **PDF** test."}
        )
        pdf_bytes = result["content"]["data"]
        with open("test_mcp.pdf", "wb") as f:
            f.write(pdf_bytes)
        print("✅ 已保存 PDF 文件: test_mcp.pdf")

        # --- 测试 2: Markdown 转 DOCX ---
        print("=== 调用 convert_to_docx ===")
        result = await session.call_tool(
            "convert_to_docx",
            {"markdown": "# Hello MCP\n\nThis is a **Word** test."}
        )
        docx_bytes = result["content"]["data"]
        with open("test_mcp.docx", "wb") as f:
            f.write(docx_bytes)
        print("✅ 已保存 Word 文件: test_mcp.docx")

        await session.close()


if __name__ == "__main__":
    asyncio.run(main())
