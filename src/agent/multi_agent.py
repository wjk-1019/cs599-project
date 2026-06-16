"""多智能体协作模块 - 基于 Supervisor 模式的多专家协作"""

from langgraph_supervisor import create_supervisor
from src.model.deepseek import create_llm
from src.config.prompts import RESEARCH_PROMPT, CODE_PROMPT


def create_multi_agent_system(tools: list = None):
    """创建多智能体协作系统

    包含：
    - research_expert: 负责研究分析任务
    - code_expert: 负责代码编程任务
    - supervisor: 负责任务分配和协调
    """
    llm = create_llm()

    from langgraph.prebuilt import create_react_agent

    research_agent = create_react_agent(
        model=llm,
        tools=tools or [],
        prompt=RESEARCH_PROMPT,
        name="research_expert",
    )

    code_agent = create_react_agent(
        model=llm,
        tools=tools or [],
        prompt=CODE_PROMPT,
        name="code_expert",
    )

    supervisor = create_supervisor(
        agents=[research_agent, code_agent],
        model=llm,
        prompt=(
            "你是一个任务调度 supervisor。根据用户的需求，将任务分配给合适的专家：\n"
            "- 如果问题涉及研究、分析、调研，分配给 research_expert\n"
            "- 如果问题涉及代码、编程、技术实现，分配给 code_expert\n"
            "- 如果问题简单，可以直接回答"
        ),
    )

    return supervisor.compile()
