# 文档转换

## 运行模式

```shell
# mcp 模式，通过 MCP stdio 与 AI Agent 交互。
python server.py --mode mcp

# HTTP API 调试模式，方便 curl/Postman 测试
python server.py --mode http --host 0.0.0.0 --port 8081
```

##  调试

```shell
curl -X POST http://localhost:8081/convert/pdf \
    -H "Content-Type: application/json" \
    -d '{"markdown": "# Hello PDF\n\nThis is a test."}'
```

响应: hex/base64 编码的 PDF 字节流
```json
{
  "pdf_base64": "25504446...." 
}
```

