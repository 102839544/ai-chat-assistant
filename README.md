# 🤖 AI Chat Assistant

基于 **Ollama** 的本地大模型聊天助手，无需 API Key，完全免费开源！

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

---

## ✨ 功能特性

- 💬 **本地大模型对话** - 使用 Ollama 运行开源模型（Llama 3、Mistral、Qwen 等）
- 🎨 **简洁 UI** - 基于 Gradio 的友好界面
- ⚙️ **可调参数** - 温度、最大回复长度自由调整
- 📦 **多模型支持** - 一键切换不同模型
- 🆓 **完全免费** - 无需任何 API Key

---

## 🚀 快速开始

### 1. 安装 Ollama

访问 https://ollama.com 下载并安装 Ollama。

### 2. 拉取大模型

```bash
# 推荐模型（选一个）
ollama pull llama3      # Meta Llama 3（推荐）
ollama pull mistral     # Mistral（轻量高效）
ollama pull qwen        # 阿里通义千问
ollama pull gemma       # Google Gemma
```

### 3. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 4. 启动应用

```bash
python src/app.py
```

访问 http://localhost:7860 开始聊天！

---

## 📦 项目结构

```
ai-chat-assistant/
├── src/
│   └── app.py          # 主程序
├── tests/              # 测试文件
├── docs/               # 文档
├── requirements.txt    # Python 依赖
├── README.md           # 项目说明
└── LICENSE             # MIT 许可证
```

---

## 🛠️ 技术栈

- **Python 3.8+**
- **Gradio** - Web UI 框架
- **Ollama** - 本地大模型运行环境
- **Requests** - HTTP 请求库

---

## 📝 使用示例

1. 启动 Ollama 服务：`ollama serve`
2. 运行应用：`python src/app.py`
3. 打开浏览器访问 http://localhost:7860
4. 选择模型，开始对话！

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 License

MIT License - 详见 [LICENSE](LICENSE) 文件

---

## ⭐ Star History

如果这个项目对你有帮助，欢迎点个 Star ⭐

---

## 📧 联系方式

- GitHub Issues: https://github.com/102839544/ai-chat-assistant/issues

---

**⚠️ 注意**：首次使用请确保 Ollama 已安装并运行，且已拉取至少一个大模型。
