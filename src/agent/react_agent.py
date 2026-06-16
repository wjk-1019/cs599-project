"""ReAct 智能体 - 基于 LangGraph 的推理-行动循环智能体"""

import asyncio
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from src.model.deepseek import create_llm
from src.config.prompts import SYSTEM_PROMPT


class DeepAgent:
    """基于 ReAct 模式的智能体，支持工具调用和对话记忆"""

    def __init__(self, tools: list, system_prompt: str = SYSTEM_PROMPT):
        self.llm = create_llm()
        self.tools = tools
        self.memory = MemorySaver()
        self.agent = create_react_agent(
            model=self.llm,
            tools=self.tools,
            checkpointer=self.memory,
            prompt=system_prompt,
        )

    def chat(self, user_input: str, thread_id: str = "default") -> str:
        """同步对话接口"""
        config = {"configurable": {"thread_id": thread_id}}
        result = self.agent.invoke(
            {"messages": [("user", user_input)]},
            config=config,
        )
        return result["messages"][-1].content

    async def achat(self, user_input: str, thread_id: str = "default") -> str:
        """异步对话接口"""
        config = {"configurable": {"thread_id": thread_id}}
        result = await self.agent.ainvoke(
            {"messages": [("user", user_input)]},
            config=config,
        )
        return result["messages"][-1].content

    async def astream(self, user_input: str, thread_id: str = "default"):
        """异步流式输出接口"""
        config = {"configurable": {"thread_id": thread_id}}
        async for chunk in self.agent.astream(
            {"messages": [("user", user_input)]},
            config=config,
        ):
            yield chunk
