"""可观测性模块 - 执行追踪与性能监控"""

import time
import json
import os
from functools import wraps
from datetime import datetime


class TraceLogger:
    """智能体执行追踪日志

    记录每次工具调用、LLM 推理的耗时和输入输出，
    用于评估智能体行为和性能分析。
    """

    def __init__(self, log_dir: str = ".checkpoints/traces"):
        self.log_dir = log_dir
        os.makedirs(log_dir, exist_ok=True)
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.logs = []

    def log_event(self, event_type: str, data: dict):
        """记录事件"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,
            **data,
        }
        self.logs.append(entry)
        return entry

    def log_tool_call(self, tool_name: str, input_data: str, output: str, duration_ms: float):
        """记录工具调用"""
        return self.log_event("tool_call", {
            "tool": tool_name,
            "input": input_data[:500],
            "output": output[:500],
            "duration_ms": round(duration_ms, 2),
        })

    def log_llm_call(self, model: str, prompt_tokens: int = 0, completion_tokens: int = 0, duration_ms: float = 0):
        """记录 LLM 调用"""
        return self.log_event("llm_call", {
            "model": model,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "duration_ms": round(duration_ms, 2),
        })

    def log_agent_step(self, step: int, action: str, observation: str = ""):
        """记录智能体步骤"""
        return self.log_event("agent_step", {
            "step": step,
            "action": action,
            "observation": observation[:300],
        })

    def save(self):
        """保存追踪日志"""
        filepath = os.path.join(self.log_dir, f"trace_{self.session_id}.json")
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.logs, f, ensure_ascii=False, indent=2)
        return filepath

    def get_summary(self) -> dict:
        """获取执行摘要"""
        tool_calls = [l for l in self.logs if l["type"] == "tool_call"]
        llm_calls = [l for l in self.logs if l["type"] == "llm_call"]
        total_tool_time = sum(l.get("duration_ms", 0) for l in tool_calls)
        total_llm_time = sum(l.get("duration_ms", 0) for l in llm_calls)

        return {
            "total_events": len(self.logs),
            "tool_calls": len(tool_calls),
            "llm_calls": len(llm_calls),
            "total_tool_time_ms": round(total_tool_time, 2),
            "total_llm_time_ms": round(total_llm_time, 2),
            "tools_used": list(set(l.get("tool", "") for l in tool_calls)),
        }


def timed(func):
    """计时装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        duration = (time.time() - start) * 1000
        print(f"  [计时] {func.__name__}: {duration:.1f}ms")
        return result
    return wrapper
