"""示例1: 单智能体对话 - 展示 ReAct Agent 的工具调用和多轮对话能力"""

import os
import io
import time
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.rule import Rule

from src.agent.react_agent import DeepAgent
from src.tools.registry import get_default_tools
from src.memory.conversation import ConversationMemory
from src.utils.monitor import TraceLogger

# 强制 Rich 内部 buffer 使用 UTF-8
console = Console(record=True, file=io.StringIO(), force_terminal=True, color_system="truecolor")

# 同时创建一个终端输出用的 console（无 emoji，兼容 GBK）
term = Console(record=True, color_system="truecolor")

TEST_QUESTIONS = [
    "请帮我计算 (15 * 23 + 47) / 8 的结果",
    "再算一下 sin(3.14/2) + cos(0) 等于多少？",
    "帮我把前面的计算过程和结果整理成一份笔记，写入文件 notes.md",
]


def main():
    term.print()
    term.print(Panel(
        "[bold cyan]DeepAgent[/bold cyan] - 单智能体对话示例\n"
        "[dim]展示: 工具调用(计算器) + 文件操作 + 多轮记忆[/dim]",
        border_style="cyan",
        padding=(1, 2),
    ))
    term.print()

    # 初始化
    tools = get_default_tools()
    agent = DeepAgent(tools=tools)
    memory = ConversationMemory()
    trace = TraceLogger()
    thread_id = "demo_chat"

    for i, question in enumerate(TEST_QUESTIONS, 1):
        term.print(Rule(f"[bold yellow]第 {i} 轮对话[/bold yellow]"))
        term.print(f"\n[bold blue]用户:[/bold blue] {question}\n")

        memory.add_message(thread_id, "human", question)

        start = time.time()
        response = agent.chat(question, thread_id=thread_id)
        duration = (time.time() - start) * 1000

        memory.add_message(thread_id, "ai", response)
        trace.log_agent_step(i, question, response)

        term.print(f"[bold green]DeepAgent:[/bold green]")
        term.print(Markdown(response))
        term.print(f"[dim]  响应耗时: {duration:.0f}ms[/dim]\n")

    # 保存
    trace.save()
    memory.save_session(thread_id)

    term.print(Rule("[bold cyan]对话结束[/bold cyan]"))
    term.print("[dim]对话记录和追踪日志已保存[/dim]")

    # 将完整输出保存到文件
    console.print()
    console.print(Panel(
        "[bold cyan]DeepAgent[/bold cyan] - 单智能体对话示例\n"
        "[dim]展示: 工具调用(计算器) + 文件操作 + 多轮记忆[/dim]",
        border_style="cyan",
        padding=(1, 2),
    ))

    import json, glob
    trace_files = sorted(glob.glob(".checkpoints/traces/trace_*.json"))
    if trace_files:
        with open(trace_files[-1], "r", encoding="utf-8") as f:
            steps = json.load(f)
        for entry in steps:
            console.print(Rule(f"Step {entry.get('step', '')}"))
            console.print(f"[bold blue]Input:[/bold blue] {entry.get('action', '')}\n")
            console.print(f"[bold green]Output:[/bold green]")
            console.print(Markdown(entry.get("observation", "")))
            console.print()

    os.makedirs("examples_output", exist_ok=True)
    console.save_text("examples_output/chat_demo.txt")


if __name__ == "__main__":
    main()
