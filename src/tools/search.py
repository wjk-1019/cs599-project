"""搜索工具 - 基于 Tavily 的网络搜索"""

from langchain_core.tools import tool


@tool
def web_search(query: str) -> str:
    """在互联网上搜索信息。

    Args:
        query: 搜索关键词
    """
    try:
        from tavily import TavilyClient
        import os
        api_key = os.getenv("TAVILY_API_KEY")
        if not api_key:
            return "搜索功能需要配置 TAVILY_API_KEY 环境变量。"
        client = TavilyClient(api_key=api_key)
        response = client.search(query=query, max_results=3)
        results = []
        for r in response.get("results", []):
            results.append(f"标题: {r['title']}\n链接: {r['url']}\n摘要: {r['content']}\n")
        return "\n---\n".join(results) if results else "未找到相关结果"
    except ImportError:
        return "请安装 tavily-python: pip install tavily-python"
    except Exception as e:
        return f"搜索失败: {e}"
