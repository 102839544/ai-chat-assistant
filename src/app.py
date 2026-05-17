#!/usr/bin/env python3
"""
AI Chat Assistant - 本地大模型聊天助手
使用 Ollama 运行开源大模型（Llama 3、Mistral 等）
无需 API Key，完全免费！
"""

import requests
import gradio as gr

OLLAMA_API_BASE = "http://localhost:11434/api"


def check_ollama_status():
    """检查 Ollama 是否运行"""
    try:
        response = requests.get(f"{OLLAMA_API_BASE}/tags", timeout=2)
        if response.status_code == 200:
            return True, response.json().get("models", [])
    except Exception:
        pass
    return False, []


def chat(user_input, history, model_name, temperature, max_tokens):
    """
    与本地大模型对话
    """
    if not user_input.strip():
        return history, ""

    # 检查 Ollama 是否运行
    ollama_running, models = check_ollama_status()
    if not ollama_running:
        error_msg = (
            "❌ Ollama 未运行！\n\n"
            "请先安装并启动 Ollama：\n"
            "1. 访问 https://ollama.com 下载安装\n"
            "2. 运行命令：ollama serve\n"
            "3. 拉取模型：ollama pull llama3"
        )
        history.append([user_input, error_msg])
        return history, ""

    # 构建对话历史
    messages = []
    for h in history:
        if len(h) == 2:
            messages.append({"role": "user", "content": h[0]})
            messages.append({"role": "assistant", "content": h[1]})
    messages.append({"role": "user", "content": user_input})

    # 调用 Ollama API
    try:
        response = requests.post(
            f"{OLLAMA_API_BASE}/chat",
            json={
                "model": model_name,
                "messages": messages,
                "stream": False,
                "options": {
                    "temperature": float(temperature),
                    "num_predict": int(max_tokens),
                },
            },
            timeout=60,
        )

        if response.status_code == 200:
            result = response.json()
            assistant_reply = result.get("message", {}).get("content", "（无回复）")
            history.append([user_input, assistant_reply])
        else:
            history.append([user_input, f"❌ 错误：{response.status_code} - {response.text}"])

    except Exception as e:
        history.append([user_input, f"❌ 异常：{str(e)}"])

    return history, ""


def get_available_models():
    """获取已安装的模型列表"""
    ollama_running, models = check_ollama_status()
    if not ollama_running:
        return gr.update(choices=["llama3"], value="llama3")
    
    model_names = [m.get("name", "unknown") for m in models]
    if not model_names:
        model_names = ["llama3"]
    
    return gr.update(choices=model_names, value=model_names[0])


def refresh_models():
    """刷新模型列表"""
    return get_available_models()


def clear_history():
    """清空对话历史"""
    return []


# 构建 Gradio 界面
with gr.Blocks(title="AI Chat Assistant", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🤖 AI Chat Assistant
        ### 本地大模型聊天助手（基于 Ollama）
        
        **首次使用？**
        1. 安装 Ollama：https://ollama.com
        2. 拉取模型：`ollama pull llama3`
        3. 启动 Ollama：`ollama serve`
        """
    )

    with gr.Row():
        with gr.Column(scale=3):
            chatbot = gr.Chatbot(height=500, show_copy_button=True)
            
            with gr.Row():
                user_input = gr.Textbox(
                    placeholder="输入你的问题...",
                    show_label=False,
                    lines=2,
                )
                send_btn = gr.Button("发送 🚀", variant="primary")
            
            clear_btn = gr.Button("清空对话 🗑️")

        with gr.Column(scale=1):
            gr.Markdown("### ⚙️ 设置")
            
            model_dropdown = gr.Dropdown(
                label="选择模型",
                choices=["llama3", "mistral", "qwen", "gemma"],
                value="llama3",
            )
            refresh_btn = gr.Button("🔄 刷新模型列表")
            
            temperature = gr.Slider(
                label="温度 (Temperature)",
                minimum=0.0,
                maximum=2.0,
                value=0.7,
                step=0.1,
            )
            
            max_tokens = gr.Slider(
                label="最大回复长度",
                minimum=64,
                maximum=4096,
                value=2048,
                step=64,
            )
            
            gr.Markdown(
                """
                ### 📦 推荐模型
                - **llama3**: Meta 最新模型
                - **mistral**: 轻量高效
                - **qwen**: 阿里通义千问
                - **gemma**: Google 开源模型
                
                拉取模型命令：
                ```
                ollama pull llama3
                ```
                """
            )

    # 事件绑定
    send_btn.click(
        chat,
        inputs=[user_input, chatbot, model_dropdown, temperature, max_tokens],
        outputs=[chatbot, user_input],
    )
    
    user_input.submit(
        chat,
        inputs=[user_input, chatbot, model_dropdown, temperature, max_tokens],
        outputs=[chatbot, user_input],
    )
    
    clear_btn.click(clear_history, outputs=[chatbot])
    refresh_btn.click(refresh_models, outputs=[model_dropdown])

    # 启动时检查 Ollama 状态
    demo.load(get_available_models, outputs=[model_dropdown])

if __name__ == "__main__":
    print("🚀 启动 AI Chat Assistant...")
    print("📝 确保 Ollama 已安装并运行：")
    print("   1. 下载：https://ollama.com")
    print("   2. 拉取模型：ollama pull llama3")
    print("   3. 启动服务：ollama serve")
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False)
