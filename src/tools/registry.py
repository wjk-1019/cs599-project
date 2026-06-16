"""工具注册中心 - 统一管理所有工具"""

from src.tools.calculator import calculator
from src.tools.file_ops import read_file, write_file, list_files


def get_default_tools() -> list:
    """获取默认工具集"""
    return [calculator, read_file, write_file, list_files]


def get_all_tools() -> list:
    """获取完整工具集（含可选工具）"""
    tools = get_default_tools()

    try:
        from src.tools.search import web_search
        tools.append(web_search)
    except ImportError:
        pass

    return tools
