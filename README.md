# DeepAgent - 基于DeepSeek的多工具AI智能体系统

## 项目简介
基于 DeepSeek 大语言模型和 LangGraph 框架构建的多工具 AI 智能体系统，支持 ReAct 推理循环、多智能体协作和 MCP 协议集成。

## 方向
方向一：Agentic AI 原生开发

## 技术栈
- AI IDE: Trae CN
- LLM: DeepSeek API
- 框架: LangGraph + LangChain
- 协议: MCP (Model Context Protocol)
- 容器: Docker (可选)

## 核心技术要素
- [√] SDD 规格驱动开发
- [√] 工具使用 / Function Calling / MCP 协议
- [√] 记忆机制（对话窗口 + 文件持久化）
- [√] 状态管理与多步骤推理（LangGraph / ReAct）     
- [√] 多智能体协作（Supervisor 模式）
- [√] 可观测性与评估（Tracing / LLMOps）

## 目录结构
```
cs599-project/
├── docs/                        # 项目文档
│   └── CS599_大作业报告.pdf      # 最终提交的报告
├── src/                         # 项目源代码
│   ├── config/                  # 配置管理
│   │   ├── settings.py          # 环境变量与系统配置
│   │   └── prompts.py           # 提示词模板
│   ├── model/                   # 模型封装
│   │   └── deepseek.py          # DeepSeek LLM 配置
│   ├── agent/                   # 智能体模块
│   │   ├── react_agent.py       # ReAct 智能体（单智能体）
│   │   ├── multi_agent.py       # 多智能体协作（Supervisor）
│   │   └── workflow.py          # LangGraph 自定义工作流
│   ├── memory/                  # 记忆管理
│   │   └── conversation.py      # 对话记忆 + 文件持久化
│   ├── tools/                   # 工具集
│   │   ├── calculator.py        # 计算器
│   │   ├── file_ops.py          # 文件操作
│   │   ├── search.py            # 网络搜索
│   │   └── registry.py          # 工具注册中心
│   ├── mcp/                     # MCP 协议集成
│   │   ├── server.py            # MCP 服务端（FastMCP）
│   │   └── client.py            # MCP 客户端
│   ├── utils/                   # 工具模块
│   │   └── monitor.py           # 可观测性追踪
│   └── main.py                  # 主入口
├── tests/                       # 测试文件
│   └── test_agent.py            # 功能测试
├── workspace/                   # 工作区（运行时生成）
├── .env.example                 # 环境变量模板
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

## 环境搭建

### 1. 依赖安装
```bash
# 创建并激活虚拟环境
conda create -n agent python=3.12
conda activate agent

# 安装依赖
pip install -r requirements.txt
```

### 2. 环境变量配置
```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，填入您的 DeepSeek API Key
# DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx
```
获取 API Key: https://platform.deepseek.com/

### 3. 启动步骤
```bash
# 启动智能体（交互式）
python -m src.main

# 运行测试
python tests/test_agent.py
```

## 运行模式
- **chat**: 单智能体对话模式 - ReAct 推理循环，支持工具调用和对话记忆
- **multi**: 多智能体协作模式 - Supervisor 协调研究专家和代码专家
- **workflow**: 工作流模式 - 多步骤推理状态机（分析 → 计划 → 执行）

<img width="1915" height="992" alt="screenshot" src="https://github.com/user-attachments/assets/e25741f1-ffd8-4397-b5fe-b317a164ac91" />
