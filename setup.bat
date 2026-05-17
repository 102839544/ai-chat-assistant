@echo off
echo ===================================
echo AI Chat Assistant - 安装脚本
echo ===================================
echo.

echo [1/3] 检查 Python 安装...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未检测到 Python！请先安装 Python 3.8+
    echo    访问：https://www.python.org/downloads/
    pause
    exit /b 1
)
echo ✅ Python 已安装
echo.

echo [2/3] 安装 Python 依赖...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ 依赖安装失败！
    pause
    exit /b 1
)
echo ✅ 依赖安装完成
echo.

echo [3/3] 检查 Ollama...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Ollama 未运行！
    echo    请先安装并启动 Ollama：
    echo    1. 下载：https://ollama.com
    echo    2. 启动：ollama serve
    echo    3. 拉取模型：ollama pull llama3
)
echo ✅ 环境检查完成
echo.

echo ===================================
echo 安装完成！
echo 启动命令：python src/app.py
echo 然后访问：http://localhost:7860
echo ===================================
pause
