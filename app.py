from fastmcp import FastMCP
app = FastMCP("My MCP Server")
#提供一個加法工具
@app.tool
def add(a: int, b: int) -> int:
    """加法工具"""
    return a + b
