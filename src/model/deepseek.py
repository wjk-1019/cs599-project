"""DeepSeek 模型封装 - 基于 OpenAI 兼容协议调用 DeepSeek API"""

from langchain_openai import ChatOpenAI
from src.config.settings import config


def create_llm(
    model: str | None = None,
    temperature: float | None = None,
    max_tokens: int | None = None,
    streaming: bool = True,
) -> ChatOpenAI:
    """创建 DeepSeek LLM 实例

    Args:
        model: 模型名称，默认使用配置中的模型
        temperature: 温度参数
        max_tokens: 最大输出 token 数
        streaming: 是否启用流式输出
    """
    cfg = config.deepseek
    cfg.validate()

    return ChatOpenAI(
        model=model or cfg.model,
        openai_api_key=cfg.api_key,
        base_url=cfg.base_url,
        temperature=temperature if temperature is not None else cfg.temperature,
        max_tokens=max_tokens or cfg.max_tokens,
        streaming=streaming,
    )
