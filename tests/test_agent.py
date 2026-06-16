"""智能体功能测试"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.tools.calculator import calculator
from src.tools.file_ops import read_file, write_file, list_files
from src.memory.conversation import ConversationMemory
from src.utils.monitor import TraceLogger


def test_calculator():
    """测试计算器工具"""
    assert calculator.invoke("2 + 3") == "5"
    assert calculator.invoke("10 * 5") == "50"
    assert calculator.invoke("100 / 4") == "25.0"
    assert calculator.invoke("2 ** 10") == "1024"
    assert calculator.invoke("sqrt(16)") == "4.0"
    print("  [PASS] calculator")


def test_file_ops():
    """测试文件操作工具"""
    write_file.invoke({"file_path": "test.txt", "content": "Hello DeepAgent"})
    result = read_file.invoke({"file_path": "test.txt"})
    assert "Hello DeepAgent" in result

    files = list_files.invoke({"directory": "."})
    assert "test.txt" in files

    os.remove(os.path.join(os.path.dirname(__file__), "..", "workspace", "test.txt"))
    print("  [PASS] file_ops")


def test_memory():
    """测试记忆管理"""
    mem = ConversationMemory(persist_dir="/tmp/test_checkpoints")

    mem.add_message("test", "human", "你好")
    mem.add_message("test", "ai", "你好！有什么可以帮助你的？")

    history = mem.get_history("test")
    assert len(history) == 2
    assert history[0].content == "你好"

    mem.save_session("test")
    mem2 = ConversationMemory(persist_dir="/tmp/test_checkpoints")
    loaded = mem2.load_session("test")
    assert loaded
    assert len(mem2.get_history("test")) == 2

    mem.clear_session("test")
    print("  [PASS] memory")


def test_trace_logger():
    """测试可观测性日志"""
    trace = TraceLogger(log_dir="/tmp/test_traces")
    trace.log_tool_call("calculator", "2+3", "5", 1.2)
    trace.log_llm_call("deepseek-chat", 100, 50, 200.0)
    trace.log_agent_step(1, "计算 2+3", "5")

    summary = trace.get_summary()
    assert summary["tool_calls"] == 1
    assert summary["llm_calls"] == 1

    filepath = trace.save()
    assert os.path.exists(filepath)

    import shutil
    shutil.rmtree("/tmp/test_traces", ignore_errors=True)
    print("  [PASS] trace_logger")


def test_prompt_templates():
    """测试提示词模板"""
    from src.config.prompts import create_chat_prompt
    prompt = create_chat_prompt()
    messages = prompt.format_messages(
        chat_history=[],
        input="你好",
    )
    assert len(messages) == 2
    assert messages[1].content == "你好"
    print("  [PASS] prompt_templates")


if __name__ == "__main__":
    print("Running tests...")
    test_calculator()
    test_file_ops()
    test_memory()
    test_trace_logger()
    test_prompt_templates()
    print("\nAll tests passed!")
