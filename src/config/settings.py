"""系统配置管理模块 - 通过环境变量加载配置，禁止硬编码API Key"""

import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


@dataclass
class DeepSeekConfig:
    """DeepSeek API 配置"""
    api_key: str = field(default_factory=lambda: os.getenv("DEEPSEEK_API_KEY", ""))
    base_url: str = field(default_factory=lambda: os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"))
    model: str = field(default_factory=lambda: os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash"))
    temperature: float = 0.7
    max_tokens: int = 4096

    def validate(self):
        if not self.api_key or self.api_key == "your_deepseek_api_key_here":
            raise ValueError(
                "请配置 DEEPSEEK_API_KEY 环境变量。\n"
                "复制 .env.example 为 .env 并填入您的 API Key。"
            )


@dataclass
class MySQLConfig:
    """MySQL 数据库配置"""
    host: str = field(default_factory=lambda: os.getenv("MYSQL_HOST", "127.0.0.1"))
    port: int = field(default_factory=lambda: int(os.getenv("MYSQL_PORT", "3306")))
    user: str = field(default_factory=lambda: os.getenv("MYSQL_USER", "root"))
    password: str = field(default_factory=lambda: os.getenv("MYSQL_PASSWORD", "root"))


@dataclass
class AppConfig:
    """应用全局配置"""
    deepseek: DeepSeekConfig = field(default_factory=DeepSeekConfig)
    mysql: MySQLConfig = field(default_factory=MySQLConfig)
    checkpoint_dir: str = ".checkpoints"
    log_level: str = "INFO"


config = AppConfig()
