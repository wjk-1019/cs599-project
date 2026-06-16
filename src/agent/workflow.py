"""LangGraph 自定义工作流 - 多步骤推理状态机"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage
from src.model.deepseek import create_llm


class AgentState(TypedDict):
    """智能体状态定义"""
    input: str
    analysis: str
    plan: str
    result: str
    messages: Annotated[list, "对话历史"]


def create_workflow():
    """创建多步骤推理工作流

    流程: 用户输入 → 需求分析 → 制定计划 → 执行并输出结果
    """
    llm = create_llm()

    def analyze_node(state: AgentState) -> AgentState:
        """需求分析节点"""
        response = llm.invoke([
            ("system", "你是一个需求分析专家。分析用户的需求，提取关键信息和目标。简洁地输出分析结果。"),
            ("human", state["input"]),
        ])
        return {"analysis": response.content}

    def plan_node(state: AgentState) -> AgentState:
        """计划制定节点"""
        response = llm.invoke([
            ("system", "你是一个计划制定专家。根据需求分析，制定详细的执行计划。"),
            ("human", f"需求分析：{state['analysis']}\n\n请制定执行计划："),
        ])
        return {"plan": response.content}

    def execute_node(state: AgentState) -> AgentState:
        """执行节点"""
        response = llm.invoke([
            ("system", "你是一个执行专家。根据计划执行任务，输出最终结果。"),
            ("human", f"需求：{state['input']}\n分析：{state['analysis']}\n计划：{state['plan']}\n\n请执行并输出结果："),
        ])
        return {
            "result": response.content,
            "messages": state.get("messages", []) + [
                HumanMessage(content=state["input"]),
                AIMessage(content=response.content),
            ],
        }

    graph = StateGraph(AgentState)
    graph.add_node("analyze", analyze_node)
    graph.add_node("plan", plan_node)
    graph.add_node("execute", execute_node)

    graph.set_entry_point("analyze")
    graph.add_edge("analyze", "plan")
    graph.add_edge("plan", "execute")
    graph.add_edge("execute", END)

    return graph.compile()
