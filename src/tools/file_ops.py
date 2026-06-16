"""文件操作工具 - 安全的文件读写"""

import os
from langchain_core.tools import tool

WORKSPACE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "workspace")
os.makedirs(WORKSPACE_DIR, exist_ok=True)


@tool
def read_file(file_path: str) -> str:
    """读取文件内容。

    Args:
        file_path: 相对于工作区的文件路径
    """
    full_path = os.path.join(WORKSPACE_DIR, file_path)
    if not os.path.exists(full_path):
        return f"文件不存在: {file_path}"
    try:
        with open(full_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"读取失败: {e}"


@tool
def write_file(file_path: str, content: str) -> str:
    """将内容写入文件。

    Args:
        file_path: 相对于工作区的文件路径
        content: 要写入的内容
    """
    full_path = os.path.join(WORKSPACE_DIR, file_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    try:
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"文件已写入: {file_path}"
    except Exception as e:
        return f"写入失败: {e}"


@tool
def list_files(directory: str = ".") -> str:
    """列出目录下的文件和子目录。

    Args:
        directory: 相对于工作区的目录路径
    """
    full_path = os.path.join(WORKSPACE_DIR, directory)
    if not os.path.exists(full_path):
        return f"目录不存在: {directory}"
    try:
        entries = []
        for entry in sorted(os.listdir(full_path)):
            full = os.path.join(full_path, entry)
            prefix = "[DIR] " if os.path.isdir(full) else "[FILE] "
            entries.append(f"{prefix}{entry}")
        return "\n".join(entries) if entries else "目录为空"
    except Exception as e:
        return f"列举失败: {e}"
