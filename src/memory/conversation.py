"""记忆管理模块 - 对话窗口记忆 + 文件持久化"""

import json
import os
from datetime import datetime
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage


class ConversationMemory:
    """对话记忆管理器

    支持：
    - 滑动窗口记忆（保留最近 N 轮对话）
    - 文件持久化（JSON 格式）
    - 对话摘要
    """

    def __init__(self, max_turns: int = 20, persist_dir: str = ".checkpoints"):
        self.max_turns = max_turns
        self.persist_dir = persist_dir
        self.sessions: dict[str, list] = {}
        os.makedirs(persist_dir, exist_ok=True)

    def add_message(self, thread_id: str, role: str, content: str):
        """添加消息到对话历史"""
        if thread_id not in self.sessions:
            self.sessions[thread_id] = []

        if role == "human":
            self.sessions[thread_id].append(HumanMessage(content=content))
        elif role == "ai":
            self.sessions[thread_id].append(AIMessage(content=content))
        elif role == "system":
            self.sessions[thread_id].append(SystemMessage(content=content))

        if len(self.sessions[thread_id]) > self.max_turns * 2:
            self.sessions[thread_id] = self.sessions[thread_id][-self.max_turns * 2:]

    def get_history(self, thread_id: str) -> list:
        """获取对话历史"""
        return self.sessions.get(thread_id, [])

    def get_context_messages(self, thread_id: str) -> list[tuple]:
        """获取用于 LLM 调用的消息元组列表"""
        history = self.get_history(thread_id)
        return [(msg.type, msg.content) for msg in history]

    def save_session(self, thread_id: str):
        """将对话历史持久化到文件"""
        history = self.get_history(thread_id)
        data = []
        for msg in history:
            data.append({
                "type": msg.type,
                "content": msg.content,
                "timestamp": datetime.now().isoformat(),
            })

        filepath = os.path.join(self.persist_dir, f"{thread_id}.json")
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_session(self, thread_id: str) -> bool:
        """从文件加载对话历史"""
        filepath = os.path.join(self.persist_dir, f"{thread_id}.json")
        if not os.path.exists(filepath):
            return False

        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.sessions[thread_id] = []
        for item in data:
            if item["type"] == "human":
                self.sessions[thread_id].append(HumanMessage(content=item["content"]))
            elif item["type"] == "ai":
                self.sessions[thread_id].append(AIMessage(content=item["content"]))
            elif item["type"] == "system":
                self.sessions[thread_id].append(SystemMessage(content=item["content"]))
        return True

    def clear_session(self, thread_id: str):
        """清除指定会话的记忆"""
        self.sessions.pop(thread_id, None)
        filepath = os.path.join(self.persist_dir, f"{thread_id}.json")
        if os.path.exists(filepath):
            os.remove(filepath)
