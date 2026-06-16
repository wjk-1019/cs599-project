"""MCP 服务端 - 基于 FastMCP 的工具服务

提供标准化的工具接口，支持通过 stdio/SSE 传输协议被外部智能体调用。
"""

import math
import operator
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DeepAgent Tools", instructions="DeepAgent 智能体的工具服务")

OPERATORS = {
    "+": operator.add, "-": operator.sub,
    "*": operator.mul, "/": operator.truediv,
    "**": operator.pow, "%": operator.mod,
}


@mcp.tool()
def calculator(expression: str) -> str:
    """计算数学表达式。支持 +, -, *, /, **, % 和数学函数(sqrt, sin, cos等)。"""
    allowed = {k: v for k, v in math.__dict__.items() if not k.startswith("_")}
    try:
        result = eval(expression, {"__builtins__": {}}, allowed)
        return str(result)
    except Exception as e:
        return f"计算错误: {e}"


@mcp.tool()
def text_analyzer(text: str, mode: str = "stats") -> str:
    """分析文本信息。

    Args:
        text: 待分析的文本
        mode: 分析模式 - 'stats'(统计), 'words'(分词), 'summary'(摘要)
    """
    if mode == "stats":
        chars = len(text)
        words = len(text.split())
        lines = len(text.split("\n"))
        return f"字符数: {chars}, 词数: {words}, 行数: {lines}"
    elif mode == "words":
        words = text.split()
        freq = {}
        for w in words:
            freq[w] = freq.get(w, 0) + 1
        sorted_freq = sorted(freq.items(), key=lambda x: -x[1])[:10]
        return "\n".join(f"{w}: {c}" for w, c in sorted_freq)
    elif mode == "summary":
        sentences = text.replace("。", "。\n").split("\n")
        return "\n".join(s.strip() for s in sentences[:3] if s.strip())
    return "不支持的分析模式"


@mcp.tool()
def datetime_info(timezone: str = "local") -> str:
    """获取当前日期和时间信息。"""
    from datetime import datetime
    now = datetime.now()
    return (
        f"日期: {now.strftime('%Y-%m-%d')}\n"
        f"时间: {now.strftime('%H:%M:%S')}\n"
        f"星期: {'一二三四五六日'[now.weekday()]}"
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
