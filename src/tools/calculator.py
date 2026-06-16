"""计算器工具 - 数学表达式求值"""

import math
import operator
from langchain_core.tools import tool

OPERATORS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "//": operator.floordiv,
    "%": operator.mod,
    "**": operator.pow,
}


@tool
def calculator(expression: str) -> str:
    """计算数学表达式。支持基本运算(+, -, *, /)和数学函数(sqrt, sin, cos等)。

    Args:
        expression: 数学表达式字符串，如 "2 + 3 * 4" 或 "sqrt(16)"
    """
    allowed_names = {
        k: v for k, v in math.__dict__.items() if not k.startswith("_")
    }
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)
    except Exception as e:
        return f"计算错误: {e}"
