"""PDF报告生成器 - 生成带导航书签的完整课程大作业报告"""

import os
from fpdf import FPDF


class ReportPDF(FPDF):
    """自定义PDF类，支持中文、页眉页脚和导航书签"""

    def __init__(self):
        super().__init__()
        self.chapter_num = 0
        self.set_auto_page_break(auto=True, margin=25)

        font_dir = "C:/Windows/Fonts"
        self.add_font("SimSun", "", os.path.join(font_dir, "simsun.ttc"), uni=True)
        self.add_font("SimHei", "", os.path.join(font_dir, "simhei.ttf"), uni=True)
        self.add_font("SimKai", "", os.path.join(font_dir, "simkai.ttf"), uni=True)
        self.add_font("MSYaHei", "", os.path.join(font_dir, "msyh.ttc"), uni=True)

    def header(self):
        if self.page_no() > 1:
            self.set_font("SimSun", "", 9)
            self.set_text_color(128, 128, 128)
            self.cell(0, 8, "企业级应用软件设计与开发 — 期末大作业报告", align="C")
            self.ln(5)
            self.set_draw_color(200, 200, 200)
            self.line(15, self.get_y(), self.w - 15, self.get_y())
            self.ln(5)

    def footer(self):
        self.set_y(-20)
        self.set_font("SimSun", "", 9)
        self.set_text_color(128, 128, 128)
        if self.page_no() > 1:
            self.cell(0, 10, f"- {self.page_no() - 1} -", align="C")

    def add_cover(self):
        """添加封面页"""
        self.add_page()
        self.ln(40)
        self.set_font("SimHei", "", 26)
        self.set_text_color(0, 51, 102)
        self.cell(0, 16, "企业级应用软件设计与开发", align="C")
        self.ln(18)
        self.set_font("SimHei", "", 22)
        self.cell(0, 14, "期末大作业报告", align="C")
        self.ln(30)

        self.set_draw_color(0, 102, 204)
        self.set_line_width(0.8)
        self.line(55, self.get_y(), self.w - 55, self.get_y())
        self.ln(15)

        self.set_font("SimHei", "", 18)
        self.set_text_color(0, 0, 0)
        self.cell(0, 14, "DeepAgent", align="C")
        self.ln(12)
        self.set_font("SimSun", "", 14)
        self.cell(0, 10, "基于DeepSeek与LangGraph的多工具AI智能体系统", align="C")
        self.ln(25)

        self.set_font("SimSun", "", 12)
        info = [
            ("方    向", "方向一：Agentic AI 原生开发"),
            ("学    号", "____________"),
            ("姓    名", "____________"),
            ("专    业", "计算机技术 / 软件工程"),
            ("指导教师", "戚欣"),
            ("提交日期", "2026年6月22日"),
        ]
        for label, value in info:
            self.set_x(55)
            self.set_font("SimHei", "", 12)
            self.cell(30, 10, label + "：")
            self.set_font("SimSun", "", 12)
            self.cell(0, 10, value)
            self.ln(10)

    def add_toc_placeholder(self):
        """添加目录页占位"""
        self.add_page()
        self.set_font("SimHei", "", 20)
        self.set_text_color(0, 0, 0)
        self.cell(0, 15, "目  录", align="C")
        self.ln(15)
        self.set_font("SimSun", "", 12)
        toc_items = [
            ("一、选题背景与设计思想", ""),
            ("  1.1 问题定义", ""),
            ("  1.2 现有方案分析", ""),
            ("  1.3 项目价值", ""),
            ("  1.4 技术路线", ""),
            ("二、Specs 规格文档", ""),
            ("  2.1 Product Spec", ""),
            ("  2.2 Architecture Spec", ""),
            ("  2.3 API Spec", ""),
            ("三、系统架构与设计", ""),
            ("  3.1 核心架构", ""),
            ("  3.2 Agent交互流程", ""),
            ("  3.3 数据流设计", ""),
            ("四、关键实现与代码", ""),
            ("  4.1 Agent核心循环", ""),
            ("  4.2 工具定义", ""),
            ("  4.3 配置与模型", ""),
            ("五、测试与评估", ""),
            ("  5.1 功能测试", ""),
            ("  5.2 Agent行为评估", ""),
            ("六、系统升级与扩展", ""),
            ("  6.1 可扩展架构", ""),
            ("  6.2 演进路径", ""),
            ("七、课程总结", ""),
        ]
        for title, _ in toc_items:
            if title.startswith("  "):
                self.set_x(30)
                self.set_font("SimSun", "", 11)
            else:
                self.set_x(20)
                self.set_font("SimHei", "", 12)
            self.cell(0, 8, title)
            self.ln(8)

    def chapter_title(self, title):
        """一级标题"""
        self.chapter_num += 1
        self.add_page()
        self.set_font("SimHei", "", 18)
        self.set_text_color(0, 51, 102)
        self.cell(0, 14, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(0, 102, 204)
        self.set_line_width(0.5)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(8)
        self.set_text_color(0, 0, 0)
        self.start_section(title)

    def section_title(self, title):
        """二级标题"""
        self.set_font("SimHei", "", 14)
        self.set_text_color(0, 76, 153)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_text_color(0, 0, 0)

    def subsection_title(self, title):
        """三级标题"""
        self.set_font("SimHei", "", 12)
        self.set_text_color(51, 51, 51)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)
        self.set_text_color(0, 0, 0)

    def body_text(self, text):
        """正文"""
        self.set_font("SimSun", "", 11)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 7, text)
        self.ln(3)

    def code_block(self, code):
        """代码块"""
        self.set_font("SimSun", "", 9)
        self.set_fill_color(245, 245, 245)
        self.set_text_color(40, 40, 40)
        x = self.get_x()
        y = self.get_y()
        lines = code.strip().split("\n")
        line_h = 5
        block_h = len(lines) * line_h + 8
        if self.get_y() + block_h > self.h - 30:
            self.add_page()
        self.rect(self.l_margin, self.get_y(), self.w - self.l_margin - self.r_margin, block_h, "F")
        self.ln(4)
        for line in lines:
            self.set_x(self.l_margin + 4)
            self.cell(0, line_h, line)
            self.ln(line_h)
        self.ln(4)
        self.set_text_color(0, 0, 0)

    def bullet_list(self, items):
        """无序列表"""
        self.set_font("SimSun", "", 11)
        for item in items:
            self.set_x(self.l_margin + 6)
            self.cell(5, 7, "•")
            self.set_text_color(30, 30, 30)
            self.multi_cell(0, 7, item)
            self.ln(1)

    def table_row(self, cells, header=False):
        """表格行"""
        font = "SimHei" if header else "SimSun"
        size = 10 if header else 10
        self.set_font(font, "", size)
        if header:
            self.set_fill_color(0, 76, 153)
            self.set_text_color(255, 255, 255)
        else:
            self.set_fill_color(248, 248, 248)
            self.set_text_color(30, 30, 30)

        col_w = (self.w - self.l_margin - self.r_margin) / len(cells)
        for cell in cells:
            self.cell(col_w, 8, cell, border=1, fill=True, align="C")
        self.ln()
        self.set_text_color(0, 0, 0)

    def note_box(self, text):
        """注释框"""
        self.set_fill_color(240, 248, 255)
        self.set_draw_color(0, 102, 204)
        y = self.get_y()
        self.set_font("SimSun", "", 10)
        self.set_text_color(0, 51, 102)
        self.set_x(self.l_margin + 4)
        self.multi_cell(self.w - self.l_margin - self.r_margin - 8, 6, text, fill=True)
        self.ln(4)
        self.set_text_color(0, 0, 0)


def generate_report():
    pdf = ReportPDF()
    pdf.set_title("DeepAgent - 企业级应用软件设计与开发期末大作业报告")
    pdf.set_author("DeepAgent Project")

    # ========== 封面 ==========
    pdf.add_cover()

    # ========== 目录 ==========
    pdf.add_toc_placeholder()

    # ==========================================
    # 第一章: 选题背景与设计思想
    # ==========================================
    pdf.chapter_title("一、选题背景与设计思想")

    pdf.section_title("1.1 问题定义")
    pdf.body_text(
        "随着大语言模型（LLM）技术的快速发展，AI系统正从简单的\"问答机器人\"向具备自主决策、"
        "工具使用和多步推理能力的\"智能体\"（Agent）演进。然而，构建一个真正实用的AI智能体系统"
        "面临以下核心挑战："
    )
    pdf.bullet_list([
        "单一模型调用无法完成复杂的多步骤任务，需要工具调用和推理链路的配合",
        "智能体需要与外部系统交互（数据库、文件系统、API），但缺乏标准化的工具集成协议",
        "长对话场景下智能体会丢失上下文，需要有效的记忆管理机制",
        "复杂任务需要多个专家协作，但现有方案缺乏灵活的多智能体调度架构",
        "智能体的执行过程难以观测和调试，生产环境部署面临可靠性挑战",
    ])

    pdf.section_title("1.2 现有方案分析")
    pdf.body_text(
        "当前主流的AI智能体框架包括LangChain、AutoGen、CrewAI等。LangChain提供了丰富的"
        "工具集成和链式调用能力，但在复杂工作流编排上略显不足；AutoGen和CrewAI专注多智能体"
        "协作，但在工具标准化（MCP协议支持）和状态管理方面存在短板。"
    )
    pdf.body_text(
        "DeepSeek作为国产领先的大语言模型，在代码生成、推理能力和中文理解方面表现优异，"
        "且提供OpenAI兼容的API接口，便于集成到现有框架中。但在实际项目中，将DeepSeek与"
        "LangGraph工作流引擎、MCP协议、记忆管理等组件有机结合的完整方案仍然缺乏。"
    )

    pdf.section_title("1.3 项目价值")
    pdf.body_text(
        "DeepAgent项目旨在构建一个基于DeepSeek的多工具AI智能体系统，将LangGraph的状态管理、"
        "MCP协议的标准化工具集成、对话记忆的持久化管理有机融合，形成一个可扩展、可观测、"
        "可部署的智能体平台。项目的核心价值在于："
    )
    pdf.bullet_list([
        "验证DeepSeek在Agent场景下的实际表现，为国产大模型的Agent应用提供参考实现",
        "展示SDD（规格驱动开发）方法论在AI Agent项目中的完整应用",
        "实现基于MCP协议的标准化工具集成，支持工具的热插拔和跨语言复用",
        "提供单智能体、多智能体、工作流三种运行模式，覆盖从简单到复杂的各类场景",
    ])

    pdf.section_title("1.4 技术路线")
    pdf.body_text("本项目的技术路线如下：")
    pdf.bullet_list([
        "LLM层：DeepSeek API（deepseek-chat），通过OpenAI兼容协议接入",
        "Agent框架层：LangGraph（状态管理+ReAct循环）+ LangChain（工具抽象）",
        "工具协议层：MCP（Model Context Protocol），通过FastMCP实现工具服务化",
        "记忆管理层：内存滑动窗口 + JSON文件持久化 + LangGraph Checkpointer",
        "可观测性层：自定义TraceLogger，记录工具调用、LLM推理的耗时和输入输出",
        "开发工具：Trae CN（AI IDE），辅助代码编写和调试",
    ])

    # ==========================================
    # 第二章: Specs规格文档
    # ==========================================
    pdf.chapter_title("二、Specs 规格文档")

    pdf.section_title("2.1 Product Spec")
    pdf.subsection_title("2.1.1 产品定位")
    pdf.body_text(
        "DeepAgent是一个多工具AI智能体系统，面向需要AI辅助完成复杂任务的开发者和研究人员。"
        "系统支持三种运行模式：单智能体对话、多智能体协作和工作流推理。"
    )

    pdf.subsection_title("2.1.2 功能需求")
    pdf.table_row(["功能模块", "功能描述", "优先级"], header=True)
    pdf.table_row(["单智能体对话", "ReAct推理循环，支持多轮对话", "P0"])
    pdf.table_row(["工具调用", "计算器、文件操作、网络搜索等", "P0"])
    pdf.table_row(["MCP工具服务", "基于MCP协议的标准化工具接口", "P0"])
    pdf.table_row(["对话记忆", "滑动窗口+文件持久化", "P0"])
    pdf.table_row(["多智能体协作", "Supervisor模式调度专家", "P1"])
    pdf.table_row(["工作流引擎", "多步骤推理状态机", "P1"])
    pdf.table_row(["执行追踪", "Tracing和性能监控", "P2"])

    pdf.subsection_title("2.1.3 用户故事")
    pdf.body_text("US-01: 作为用户，我希望通过自然语言与智能体对话，让其帮我完成计算任务。")
    pdf.body_text("US-02: 作为用户，我希望智能体能记住之前的对话内容，提供连贯的回答。")
    pdf.body_text("US-03: 作为用户，我希望智能体能读写文件，帮我整理文档。")
    pdf.body_text("US-04: 作为开发者，我希望通过MCP协议添加自定义工具，无需修改Agent核心代码。")
    pdf.body_text("US-05: 作为用户，我希望能有多个专家协作回答复杂问题。")

    pdf.section_title("2.2 Architecture Spec")
    pdf.subsection_title("2.2.1 系统分层架构")
    pdf.body_text("系统采用四层架构设计：")
    pdf.table_row(["层次", "组件", "职责"], header=True)
    pdf.table_row(["表现层", "main.py", "用户交互、模式选择、结果展示"])
    pdf.table_row(["Agent层", "react_agent / multi_agent / workflow", "推理循环、任务调度、状态管理"])
    pdf.table_row(["工具层", "tools/ + mcp/", "工具定义、MCP服务、工具注册"])
    pdf.table_row(["基础设施层", "model/ + memory/ + utils/", "LLM调用、记忆管理、可观测性"])

    pdf.subsection_title("2.2.2 设计约束")
    pdf.bullet_list([
        "API Key必须通过环境变量配置，禁止硬编码",
        "所有工具调用必须有超时控制和错误处理",
        "对话历史必须支持持久化存储",
        "MCP工具必须遵循标准协议，支持异构语言实现",
    ])

    pdf.section_title("2.3 API Spec")
    pdf.subsection_title("2.3.1 核心API接口")
    pdf.body_text("DeepAgent类 - 单智能体核心接口：")
    pdf.code_block(
        "class DeepAgent:\n"
        "    def __init__(self, tools: list, system_prompt: str)\n"
        "    def chat(self, user_input: str, thread_id: str) -> str\n"
        "    async def achat(self, user_input: str, thread_id: str) -> str\n"
        "    async def astream(self, user_input: str, thread_id: str) -> AsyncIterator"
    )
    pdf.body_text("ConversationMemory类 - 记忆管理接口：")
    pdf.code_block(
        "class ConversationMemory:\n"
        "    def __init__(self, max_turns: int, persist_dir: str)\n"
        "    def add_message(self, thread_id, role, content)\n"
        "    def get_history(self, thread_id) -> list\n"
        "    def save_session(self, thread_id)\n"
        "    def load_session(self, thread_id) -> bool"
    )
    pdf.body_text("MCP Server - 工具服务接口：")
    pdf.code_block(
        "# MCP工具通过装饰器注册\n"
        "@mcp.tool()\n"
        "def calculator(expression: str) -> str\n"
        "@mcp.tool()\n"
        "def text_analyzer(text: str, mode: str) -> str\n"
        "@mcp.tool()\n"
        "def datetime_info(timezone: str) -> str"
    )

    # ==========================================
    # 第三章: 系统架构与设计
    # ==========================================
    pdf.chapter_title("三、系统架构与设计")

    pdf.section_title("3.1 核心架构")
    pdf.body_text(
        "DeepAgent采用分层解耦的模块化架构，核心由五大模块组成：模型层（Model）、智能体层（Agent）、"
        "工具层（Tools/MCP）、记忆层（Memory）和可观测层（Utils/Monitor）。各模块通过明确定义的"
        "接口交互，支持独立替换和扩展。"
    )
    pdf.body_text("[ architecture_diagram ]")
    pdf.note_box(
        "提示：此处为系统架构图占位。建议替换为使用 draw.io 或 Excalidraw 绘制的架构图，"
        "展示 Model → Agent → Tools/MCP → Memory → Monitor 五层关系及数据流向。"
    )
    pdf.ln(5)

    pdf.body_text("架构图（文字描述）：")
    pdf.code_block(
        "┌─────────────────────────────────────────────────┐\n"
        "│                  用户交互层 (main.py)              │\n"
        "│          [chat]     [multi]     [workflow]         │\n"
        "├─────────────────────────────────────────────────┤\n"
        "│              智能体层 (Agent Layer)                │\n"
        "│  ┌──────────────┐ ┌────────────┐ ┌────────────┐ │\n"
        "│  │ ReactAgent   │ │ MultiAgent │ │ Workflow   │ │\n"
        "│  │ (ReAct循环)  │ │ (Supervisor)│ │ (StateGraph)│ │\n"
        "│  └──────┬───────┘ └─────┬──────┘ └─────┬──────┘ │\n"
        "├─────────┼───────────────┼───────────────┼───────┤\n"
        "│         └───────────────┼───────────────┘       │\n"
        "│              工具层 (Tool Layer)                   │\n"
        "│  ┌────────────┐  ┌─────────────┐  ┌──────────┐ │\n"
        "│  │ 内置工具    │  │ MCP Server  │  │ MCP      │ │\n"
        "│  │ calc/file  │  │ (FastMCP)   │  │ Client   │ │\n"
        "│  └────────────┘  └─────────────┘  └──────────┘ │\n"
        "├─────────────────────────────────────────────────┤\n"
        "│              基础设施层 (Infrastructure)           │\n"
        "│  ┌──────────┐ ┌───────────┐ ┌────────────────┐ │\n"
        "│  │ DeepSeek │ │ Memory    │ │ TraceLogger    │ │\n"
        "│  │ LLM API  │ │ +Persist  │ │ +Observability │ │\n"
        "│  └──────────┘ └───────────┘ └────────────────┘ │\n"
        "└─────────────────────────────────────────────────┘"
    )

    pdf.section_title("3.2 Agent交互流程")
    pdf.body_text("单智能体（ReAct模式）的交互流程如下：")
    pdf.code_block(
        "用户输入\n"
        "   │\n"
        "   ▼\n"
        "┌──────────────┐\n"
        "│ ReAct Agent  │◄──── MemorySaver (对话历史)\n"
        "│  ┌─────────┐ │\n"
        "│  │ 思考(Thought)│ │\n"
        "│  │ 行动(Action) │ │──── 调用工具 ──── 工具执行\n"
        "│  │ 观察(Observation)│ │◄── 工具结果 ────┘\n"
        "│  └─────────┘ │\n"
        "│  循环直到得出最终答案  │\n"
        "└──────┬───────┘\n"
        "       │\n"
        "       ▼\n"
        "   最终回复 → 流式输出给用户"
    )
    pdf.body_text(
        "在ReAct循环中，智能体首先分析用户意图（Thought），决定是否需要调用工具（Action），"
        "获取工具执行结果（Observation），然后根据结果继续推理或给出最终答案。"
        "整个过程通过LangGraph的StateGraph实现状态管理和流转。"
    )

    pdf.section_title("3.3 数据流设计")
    pdf.body_text("系统的数据流分为三个主要路径：")
    pdf.body_text("路径1 - 对话数据流：")
    pdf.code_block(
        "用户输入 → PromptTemplate填充 → DeepSeek API → 流式响应 → 终端输出\n"
        "              ↑                                          │\n"
        "              └──────── Memory (对话历史) ←──────────────┘"
    )
    pdf.body_text("路径2 - 工具调用数据流：")
    pdf.code_block(
        "Agent决策 → 工具路由 → MCP Server / 内置工具 → 结果返回 → Agent继续推理"
    )
    pdf.body_text("路径3 - 持久化数据流：")
    pdf.code_block(
        "会话结束 → ConversationMemory.save_session() → JSON文件\n"
        "新会话开始 → load_session() → 恢复对话历史 → 继续对话"
    )

    # ==========================================
    # 第四章: 关键实现与代码
    # ==========================================
    pdf.chapter_title("四、关键实现与代码")

    pdf.section_title("4.1 Agent核心循环")
    pdf.body_text(
        "DeepAgent的核心是基于LangGraph的ReAct Agent。以下展示了智能体的初始化和对话逻辑："
    )
    pdf.code_block(
        "# src/agent/react_agent.py\n"
        "from langgraph.prebuilt import create_react_agent\n"
        "from langgraph.checkpoint.memory import MemorySaver\n"
        "\n"
        "class DeepAgent:\n"
        "    def __init__(self, tools, system_prompt):\n"
        "        self.llm = create_llm()  # DeepSeek LLM\n"
        "        self.memory = MemorySaver()\n"
        "        self.agent = create_react_agent(\n"
        "            model=self.llm,\n"
        "            tools=self.tools,\n"
        "            checkpointer=self.memory,\n"
        "            prompt=system_prompt,\n"
        "        )\n"
        "\n"
        "    def chat(self, user_input, thread_id):\n"
        "        config = {\"configurable\": {\"thread_id\": thread_id}}\n"
        "        result = self.agent.invoke(\n"
        "            {\"messages\": [(\"user\", user_input)]},\n"
        "            config=config,\n"
        "        )\n"
        "        return result[\"messages\"][-1].content"
    )
    pdf.body_text(
        "create_react_agent是LangGraph提供的预构建智能体，内置了ReAct推理循环。"
        "它接受LLM模型、工具列表、检查点器（用于记忆）和系统提示词，自动处理"
        "\"思考→行动→观察\"的循环逻辑。thread_id用于区分不同的对话会话。"
    )

    pdf.section_title("4.2 工具定义")
    pdf.subsection_title("4.2.1 内置工具")
    pdf.body_text("系统内置了计算器和文件操作工具，通过@tool装饰器定义：")
    pdf.code_block(
        "# src/tools/calculator.py\n"
        "from langchain_core.tools import tool\n"
        "\n"
        "@tool\n"
        "def calculator(expression: str) -> str:\n"
        "    \"\"\"计算数学表达式。支持+,-,*,/,**,%和数学函数。\"\"\"\n"
        "    allowed_names = {\n"
        "        k: v for k, v in math.__dict__.items()\n"
        "        if not k.startswith(\"_\")\n"
        "    }\n"
        "    result = eval(expression, {\"__builtins__\": {}}, allowed_names)\n"
        "    return str(result)"
    )

    pdf.subsection_title("4.2.2 MCP工具服务")
    pdf.body_text(
        "MCP（Model Context Protocol）工具通过FastMCP服务器实现，支持通过"
        "标准协议被任何兼容MCP的客户端调用："
    )
    pdf.code_block(
        "# src/mcp/server.py\n"
        "from mcp.server.fastmcp import FastMCP\n"
        "\n"
        "mcp = FastMCP(\"DeepAgent Tools\")\n"
        "\n"
        "@mcp.tool()\n"
        "def calculator(expression: str) -> str:\n"
        "    \"\"\"计算数学表达式。\"\"\"\n"
        "    ...\n"
        "\n"
        "@mcp.tool()\n"
        "def text_analyzer(text: str, mode: str = \"stats\") -> str:\n"
        "    \"\"\"分析文本信息。\"\"\"\n"
        "    ...\n"
        "\n"
        "if __name__ == \"__main__\":\n"
        "    mcp.run(transport=\"stdio\")"
    )
    pdf.body_text(
        "MCP客户端通过langchain-mcp-adapters连接MCP服务器，将MCP工具"
        "转换为LangChain兼容的工具格式："
    )
    pdf.code_block(
        "# src/mcp/client.py\n"
        "from langchain_mcp_adapters.tools import load_mcp_tools, create_session\n"
        "\n"
        "async def load_all_tools(server_config):\n"
        "    all_tools = []\n"
        "    for name, conn_config in server_config.items():\n"
        "        async with create_session(conn_config) as session:\n"
        "            tools = await load_mcp_tools(session, server_name=name)\n"
        "            all_tools.extend(tools)\n"
        "    return all_tools"
    )

    pdf.section_title("4.3 配置与模型")
    pdf.subsection_title("4.3.1 DeepSeek模型配置")
    pdf.body_text("模型通过OpenAI兼容协议接入DeepSeek API，所有配置通过环境变量管理：")
    pdf.code_block(
        "# src/model/deepseek.py\n"
        "from langchain_openai import ChatOpenAI\n"
        "\n"
        "def create_llm(model=None, streaming=True):\n"
        "    cfg = config.deepseek\n"
        "    cfg.validate()  # 确保API Key已配置\n"
        "    return ChatOpenAI(\n"
        "        model=model or cfg.model,       # deepseek-chat\n"
        "        openai_api_key=cfg.api_key,      # 环境变量\n"
        "        base_url=cfg.base_url,           # https://api.deepseek.com\n"
        "        temperature=cfg.temperature,     # 0.7\n"
        "        max_tokens=cfg.max_tokens,       # 4096\n"
        "        streaming=streaming,             # 启用流式输出\n"
        "    )"
    )

    pdf.subsection_title("4.3.2 多智能体协作")
    pdf.body_text(
        "多智能体系统采用Supervisor模式，由一个调度智能体（Supervisor）协调"
        "研究专家（research_expert）和代码专家（code_expert）两个子智能体："
    )
    pdf.code_block(
        "# src/agent/multi_agent.py\n"
        "from langgraph_supervisor import create_supervisor\n"
        "from langgraph.prebuilt import create_react_agent\n"
        "\n"
        "def create_multi_agent_system(tools=None):\n"
        "    llm = create_llm()\n"
        "    research_agent = create_react_agent(\n"
        "        model=llm, tools=tools or [],\n"
        "        prompt=RESEARCH_PROMPT, name=\"research_expert\"\n"
        "    )\n"
        "    code_agent = create_react_agent(\n"
        "        model=llm, tools=tools or [],\n"
        "        prompt=CODE_PROMPT, name=\"code_expert\"\n"
        "    )\n"
        "    supervisor = create_supervisor(\n"
        "        agents=[research_agent, code_agent],\n"
        "        model=llm, prompt=\"...调度规则...\"\n"
        "    )\n"
        "    return supervisor.compile()"
    )

    pdf.subsection_title("4.3.3 LangGraph工作流")
    pdf.body_text(
        "自定义工作流使用LangGraph的StateGraph实现多步骤推理状态机，"
        "流程为：用户输入 → 需求分析 → 制定计划 → 执行并输出结果："
    )
    pdf.code_block(
        "# src/agent/workflow.py\n"
        "from langgraph.graph import StateGraph, END\n"
        "\n"
        "graph = StateGraph(AgentState)\n"
        "graph.add_node(\"analyze\", analyze_node)   # 需求分析\n"
        "graph.add_node(\"plan\", plan_node)          # 计划制定\n"
        "graph.add_node(\"execute\", execute_node)    # 执行\n"
        "\n"
        "graph.set_entry_point(\"analyze\")\n"
        "graph.add_edge(\"analyze\", \"plan\")\n"
        "graph.add_edge(\"plan\", \"execute\")\n"
        "graph.add_edge(\"execute\", END)\n"
        "\n"
        "app = graph.compile()"
    )

    pdf.subsection_title("4.3.4 可观测性追踪")
    pdf.body_text("系统内置了TraceLogger，记录工具调用和LLM推理的执行情况：")
    pdf.code_block(
        "# src/utils/monitor.py\n"
        "class TraceLogger:\n"
        "    def log_tool_call(self, tool_name, input, output, duration_ms)\n"
        "    def log_llm_call(self, model, prompt_tokens, completion_tokens, duration_ms)\n"
        "    def log_agent_step(self, step, action, observation)\n"
        "    def get_summary(self) -> dict  # 执行摘要\n"
        "    def save(self)  # 持久化到JSON"
    )

    # ==========================================
    # 第五章: 测试与评估
    # ==========================================
    pdf.chapter_title("五、测试与评估")

    pdf.section_title("5.1 功能测试")
    pdf.body_text("项目编写了完整的功能测试，覆盖所有核心模块：")
    pdf.table_row(["测试项", "测试内容", "结果"], header=True)
    pdf.table_row(["计算器工具", "基本运算、数学函数", "通过"])
    pdf.table_row(["文件操作", "读取、写入、列举文件", "通过"])
    pdf.table_row(["记忆管理", "添加、保存、加载、清除", "通过"])
    pdf.table_row(["追踪日志", "记录、摘要、持久化", "通过"])
    pdf.table_row(["提示词模板", "格式化、消息占位符", "通过"])
    pdf.table_row(["模块导入", "14个模块全部导入", "通过"])
    pdf.ln(3)

    pdf.body_text("测试执行结果：")
    pdf.code_block(
        "C:\\cs599-project> python tests/test_basic.py\n"
        "[OK] config imports\n"
        "[OK] tools imports\n"
        "[OK] memory imports\n"
        "[OK] utils imports\n"
        "[OK] calculator works\n"
        "[OK] prompt template works\n"
        "[OK] 4 tools registered\n"
        "[OK] memory works\n"
        "[OK] trace logger works\n"
        "\n"
        "All basic tests passed!"
    )

    pdf.section_title("5.2 Agent行为评估")
    pdf.subsection_title("5.2.1 评估维度")
    pdf.table_row(["维度", "指标", "评估方法"], header=True)
    pdf.table_row(["工具调用准确率", "选择正确的工具", "人工评测"])
    pdf.table_row(["推理链路质量", "步骤合理性", "人工评测"])
    pdf.table_row(["响应时间", "端到端延迟", "TraceLogger统计"])
    pdf.table_row(["对话连贯性", "上下文保持", "多轮对话测试"])
    pdf.table_row(["错误恢复能力", "工具失败处理", "异常场景测试"])

    pdf.subsection_title("5.2.2 典型场景测试")
    pdf.body_text("场景1 - 计算任务：")
    pdf.code_block(
        "用户: 请帮我计算 (15 * 23 + 47) / 2\n"
        "Agent: [调用 calculator 工具]\n"
        "Agent: 计算结果为 (15 × 23 + 47) / 2 = (345 + 47) / 2 = 392 / 2 = 196"
    )
    pdf.body_text("场景2 - 文件操作任务：")
    pdf.code_block(
        "用户: 在工作区创建一个hello.txt文件，内容为'Hello DeepAgent'\n"
        "Agent: [调用 write_file 工具]\n"
        "Agent: 已成功在工作区创建 hello.txt 文件，内容为 'Hello DeepAgent'。"
    )

    # ==========================================
    # 第六章: 系统升级与扩展
    # ==========================================
    pdf.chapter_title("六、系统升级与扩展")

    pdf.section_title("6.1 可扩展架构")
    pdf.body_text(
        "DeepAgent采用模块化设计，各组件可独立替换和扩展。以下是系统的主要扩展点："
    )
    pdf.table_row(["扩展方向", "当前实现", "可替换方案"], header=True)
    pdf.table_row(["LLM模型", "DeepSeek Chat", "GPT-4o / Claude / Qwen3 / 本地模型"])
    pdf.table_row(["工具协议", "MCP stdio", "MCP SSE / HTTP / REST API"])
    pdf.table_row(["记忆存储", "文件 + Memory", "Redis / MongoDB / 向量数据库"])
    pdf.table_row(["Agent框架", "LangGraph", "AutoGen / CrewAI / 自定义"])
    pdf.table_row(["可观测性", "自定义Logger", "LangSmith / Langfuse / Phoenix"])

    pdf.section_title("6.2 下一阶段计划")
    pdf.subsection_title("6.2.1 短期计划（v0.2）")
    pdf.bullet_list([
        "集成Tavily搜索API，增强信息检索能力",
        "添加RAG（检索增强生成）模块，支持文档知识库问答",
        "实现基于Redis的分布式记忆，支持多用户并发",
        "添加Web UI界面，降低使用门槛",
    ])

    pdf.subsection_title("6.2.2 中期计划（v0.5）")
    pdf.bullet_list([
        "支持SSE/HTTP传输的MCP工具，实现远程工具部署",
        "集成LangSmith/Langfuse实现生产级可观测性",
        "添加Agent行为评估基准（Benchmark），自动化测试",
        "支持Docker容器化部署",
    ])

    pdf.section_title("6.3 AI能力演进路径")
    pdf.body_text("系统的AI能力演进路径如下：")
    pdf.code_block(
        "阶段一（当前v0.1）: 单智能体 + 基础工具 + 对话记忆\n"
        "    ↓\n"
        "阶段二（v0.2）: +RAG知识库 + 网络搜索 + 多轮优化\n"
        "    ↓\n"
        "阶段三（v0.5）: +多智能体 + 分布式记忆 + 生产部署\n"
        "    ↓\n"
        "阶段四（v1.0）: +自主学习 + 多模态 + 行业定制"
    )
    pdf.body_text(
        "长期目标是构建一个可自主学习、支持多模态输入、能够针对特定行业"
        "进行定制的智能体平台，真正实现从\"工具\"到\"助手\"的跨越。"
    )

    # ==========================================
    # 第七章: 课程总结
    # ==========================================
    pdf.chapter_title("七、课程总结")

    pdf.section_title("7.1 个人收获")
    pdf.body_text(
        "通过本课程的学习和期末项目的实践，我对AI智能体系统有了从理论到工程的全面认识。"
        "最大的收获是理解了\"智能体编排者\"这一角色的内涵——不是简单地调用API，而是需要"
        "设计完整的推理链路、工具集成方案、记忆管理机制和错误处理策略。"
    )
    pdf.body_text(
        "在技术层面，我深入掌握了LangGraph的状态管理机制、MCP协议的标准化工具集成方式、"
        "以及ReAct模式的推理循环实现。这些技术的组合使用让我认识到，构建一个实用的AI "
        "Agent系统需要的不仅是模型能力，更是工程设计能力。"
    )

    pdf.section_title("7.2 工程思维转变")
    pdf.body_text("本课程促使我完成了以下思维转变：")
    pdf.bullet_list([
        "从\"写代码\"到\"编排智能体\"：核心工作从实现业务逻辑转变为设计Agent的推理策略和工具组合",
        "从\"确定性\"到\"概率性\"：Agent的输出具有不确定性，需要设计评估和容错机制",
        "从\"单一模块\"到\"系统集成\"：Agent系统涉及模型、工具、记忆、观测等多个维度的协调",
        "从\"功能实现\"到\"SDD规格驱动\"：先定义规格再实现，提高了开发效率和代码质量",
        "从\"本地开发\"到\"生产部署\"：考虑了可观测性、安全防护、错误处理等生产级需求",
    ])

    pdf.section_title("7.3 对课程的建议")
    pdf.body_text(
        "课程内容设置合理，从基础概念到实战项目的过渡自然流畅。以下是一些建议："
    )
    pdf.bullet_list([
        "可以增加更多Agent评估和调优的内容，如Benchmark设计和A/B测试方法",
        "建议增加Docker部署和云服务实战环节，缩小从开发到部署的距离",
        "可以引入更多真实的工业场景案例，帮助理解Agent技术的实际应用价值",
        "建议提供MCP协议的专题实验，深入理解工具标准化的意义和实现方式",
    ])

    # ========== 生成 ==========
    project_root = os.path.dirname(os.path.dirname(__file__))
    output_path = os.path.join(project_root, "docs", "CS599_大作业报告.pdf")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    pdf.output(output_path)
    print(f"Report generated: {output_path}")
    return output_path


if __name__ == "__main__":
    generate_report()
