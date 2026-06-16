"""示例2: 工作流推理 - 展示 LangGraph 多步骤状态机的分析-计划-执行流程"""

import io
import time
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.rule import Rule
from rich.table import Table

from src.agent.workflow import create_workflow

term = Console(record=True, color_system="truecolor")

TEST_TASKS = [
    "帮我设计一个 Python 爬虫，从豆瓣电影 Top250 抓取电影名称和评分，保存为 CSV 文件",
]


def main():
    term.print()
    term.print(Panel(
        "[bold cyan]DeepAgent[/bold cyan] - 工作流推理示例\n"
        "[dim]展示: LangGraph StateGraph 多步骤推理 (分析 -> 计划 -> 执行)[/dim]",
        border_style="cyan",
        padding=(1, 2),
    ))
    term.print()

    app = create_workflow()

    for i, task in enumerate(TEST_TASKS, 1):
        term.print(Rule(f"[bold yellow]任务 {i}[/bold yellow]"))
        term.print(f"\n[bold blue]用户需求:[/bold blue] {task}\n")

        start = time.time()
        term.print("[dim]>>> 正在执行: 分析 -> 计划 -> 执行...[/dim]\n")

        result = app.invoke({
            "input": task,
            "analysis": "",
            "plan": "",
            "result": "",
            "messages": [],
        })

        duration = (time.time() - start) * 1000

        term.print(Rule("[bold cyan]阶段一: 需求分析[/bold cyan]"))
        term.print(Markdown(result.get("analysis", "")))
        term.print()

        term.print(Rule("[bold cyan]阶段二: 执行计划[/bold cyan]"))
        term.print(Markdown(result.get("plan", "")))
        term.print()

        term.print(Rule("[bold cyan]阶段三: 执行结果[/bold cyan]"))
        term.print(Markdown(result.get("result", "")))
        term.print()

        table = Table(title="执行摘要", border_style="cyan")
        table.add_column("指标", style="bold")
        table.add_column("值")
        table.add_row("任务", task[:50] + "...")
        table.add_row("总耗时", f"{duration:.0f}ms")
        table.add_row("分析长度", f"{len(result.get('analysis', ''))} 字符")
        table.add_row("计划长度", f"{len(result.get('plan', ''))} 字符")
        table.add_row("结果长度", f"{len(result.get('result', ''))} 字符")
        term.print(table)

    term.print(Rule("[bold cyan]工作流执行完成[/bold cyan]"))


if __name__ == "__main__":
    main()
