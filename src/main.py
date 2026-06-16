"""DeepAgent 主入口 - 交互式智能体运行"""

import asyncio
import sys
import os

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

from src.agent.react_agent import DeepAgent
from src.agent.multi_agent import create_multi_agent_system
from src.agent.workflow import create_workflow
from src.tools.registry import get_default_tools
from src.memory.conversation import ConversationMemory
from src.utils.monitor import TraceLogger

console = Console()


def print_banner():
    console.print(Panel(
        "[bold cyan]DeepAgent[/bold cyan] - 基于 DeepSeek 的多工具智能体系统\n"
        "[dim]支持模式: chat / multi / workflow / quit[/dim]",
        border_style="cyan",
    ))


def run_chat_mode():
    """单智能体对话模式"""
    tools = get_default_tools()
    agent = DeepAgent(tools=tools)
    memory = ConversationMemory()
    trace = TraceLogger()

    console.print("[green]已进入单智能体对话模式[/green] (输入 'back' 返回)\n")

    thread_id = "chat_session"
    while True:
        try:
            user_input = console.input("[bold blue]你: [/bold blue]")
            if user_input.strip().lower() == "back":
                break
            if not user_input.strip():
                continue

            memory.add_message(thread_id, "human", user_input)

            start_time = asyncio.get_event_loop().time()
            response = agent.chat(user_input, thread_id=thread_id)
            duration = (asyncio.get_event_loop().time() - start_time) * 1000

            memory.add_message(thread_id, "ai", response)
            trace.log_agent_step(1, user_input, response)

            console.print(f"\n[bold green]DeepAgent:[/bold green]")
            console.print(Markdown(response))
            console.print(f"[dim]({duration:.0f}ms)[/dim]\n")

        except KeyboardInterrupt:
            break
        except Exception as e:
            console.print(f"[red]错误: {e}[/red]")

    trace.save()
    memory.save_session(thread_id)
    console.print("[dim]对话记录已保存[/dim]")


def run_multi_agent_mode():
    """多智能体协作模式"""
    console.print("[green]已进入多智能体协作模式[/green] (输入 'back' 返回)\n")

    try:
        app = create_multi_agent_system()
        thread_id = "multi_session"

        while True:
            try:
                user_input = console.input("[bold blue]你: [/bold blue]")
                if user_input.strip().lower() == "back":
                    break
                if not user_input.strip():
                    continue

                result = app.invoke({
                    "messages": [("user", user_input)],
                    "config": {"configurable": {"thread_id": thread_id}},
                })

                if isinstance(result, dict) and "messages" in result:
                    last_msg = result["messages"][-1]
                    content = last_msg.content if hasattr(last_msg, "content") else str(last_msg)
                else:
                    content = str(result)

                console.print(f"\n[bold green]多智能体系统:[/bold green]")
                console.print(Markdown(content))

            except KeyboardInterrupt:
                break
            except Exception as e:
                console.print(f"[red]错误: {e}[/red]")

    except Exception as e:
        console.print(f"[red]多智能体系统初始化失败: {e}[/red]")


def run_workflow_mode():
    """工作流模式"""
    console.print("[green]已进入工作流推理模式[/green] (输入 'back' 返回)\n")

    try:
        app = create_workflow()

        while True:
            try:
                user_input = console.input("[bold blue]你: [/bold blue]")
                if user_input.strip().lower() == "back":
                    break
                if not user_input.strip():
                    continue

                console.print("[dim]正在执行: 分析 → 计划 → 执行...[/dim]")

                result = app.invoke({
                    "input": user_input,
                    "analysis": "",
                    "plan": "",
                    "result": "",
                    "messages": [],
                })

                console.print(f"\n[bold green]=== 执行结果 ===[/bold green]")
                console.print(Markdown(result.get("result", "无结果")))

                console.print(f"\n[dim]--- 分析 ---[/dim]")
                console.print(result.get("analysis", ""))
                console.print(f"\n[dim]--- 计划 ---[/dim]")
                console.print(result.get("plan", ""))

            except KeyboardInterrupt:
                break
            except Exception as e:
                console.print(f"[red]错误: {e}[/red]")

    except Exception as e:
        console.print(f"[red]工作流初始化失败: {e}[/red]")


def main():
    print_banner()

    while True:
        try:
            mode = console.input(
                "[bold yellow]选择模式[/bold yellow] "
                "[dim](chat/multi/workflow/quit): [/dim]"
            ).strip().lower()

            if mode in ("quit", "q", "exit"):
                console.print("[cyan]再见！[/cyan]")
                break
            elif mode == "chat":
                run_chat_mode()
            elif mode == "multi":
                run_multi_agent_mode()
            elif mode == "workflow":
                run_workflow_mode()
            else:
                console.print("[yellow]未知模式，请选择: chat / multi / workflow / quit[/yellow]")

        except KeyboardInterrupt:
            console.print("\n[cyan]再见！[/cyan]")
            break


if __name__ == "__main__":
    main()
