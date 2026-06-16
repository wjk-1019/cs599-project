"""MCP 客户端 - 连接 MCP 服务端并加载工具"""

import os
from langchain_mcp_adapters.tools import load_mcp_tools, create_session


MCP_SERVERS = {
    "deepagent-tools": {
        "command": "python",
        "args": [os.path.join(os.path.dirname(__file__), "server.py")],
        "transport": "stdio",
    },
}


async def load_all_tools(server_config: dict = None) -> list:
    """异步加载所有 MCP 工具

    Args:
        server_config: 服务器配置字典，默认使用内置配置
    """
    config = server_config or MCP_SERVERS
    all_tools = []
    for name, conn_config in config.items():
        async with create_session(conn_config) as session:
            tools = await load_mcp_tools(session, server_name=name)
            all_tools.extend(tools)
    return all_tools
