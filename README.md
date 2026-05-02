# My-First-AI-Chat: 轻量级异步 AI 对话助手

本项目是我的 **"8周 AI 应用开发实战计划"** 第一周的里程碑产出。通过 Python 构建了一个具备对话上下文记忆能力、支持异步并发请求的命令行聊天机器人。

## 🚀 项目亮点

- **异步非阻塞 (Asyncio)**：底层采用 `openai` 异步 SDK，实现非阻塞 API 调用，显著提升交互响应效率。
- **对话上下文管理**：通过维护动态 `messages` 列表，赋予大模型“短期记忆”，支持多轮连续对话。
- **工程化配置**：解耦环境变量，通过 `.env` 管理 API Key 等敏感信息，符合生产环境开发规范。
- **科研/专业场景设定**：预设系统级 Prompt，模拟高分子材料研发专家身份，提供专业领域问答。

## 🛠️ 技术栈

- **语言**：Python 3.10+
- **模型**：Qwen-2.5 (通过硅基流动/百炼平台接入)
- **核心库**：`openai` (Async SDK), `python-dotenv`, `asyncio`

## 📦 快速开始

### 1. 克隆本项目
```bash
git clone https://github.com/你的用户名/my-first-ai-chat.git
cd my-first-ai-chat
```

### 2. 创建并激活虚拟环境
```bash
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```
### 4. 配置环境变量
在根目录新建 .env 文件，并填入你的 API Key：

```Plaintext
API_KEY=your_sk_key_here
BASE_URL=https://api.siliconflow.cn/v1
MODEL_NAME=Qwen/Qwen2.5-7B-Instruct
```

### 5. 运行程序

```Bash
python chat.py
```