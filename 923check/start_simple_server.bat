@echo off
echo 启动简化推理服务器...
echo ========================================

cd /d "C:\Users\33305\Desktop\923check"

echo 检查模型文件...
if exist "models\best.pt" (
    echo ✅ 模型文件存在
    echo 📏 文件大小: 
    dir "models\best.pt" | findstr "best.pt"
) else (
    echo ❌ 模型文件不存在
    echo 💡 请确保模型文件已正确复制到 models\best.pt
    pause
    exit /b 1
)

echo.
echo 检查Python环境...
python --version 2>nul
if %errorlevel% neq 0 (
    echo ❌ Python不可用，尝试其他方法...
    py --version 2>nul
    if %errorlevel% neq 0 (
        echo ❌ Python环境不可用
        echo 💡 请安装Python或使用Anaconda
        pause
        exit /b 1
    ) else (
        echo ✅ 使用 py 命令
        set PYTHON_CMD=py
    )
) else (
    echo ✅ 使用 python 命令
    set PYTHON_CMD=python
)

echo.
echo 启动简化推理服务器...
%PYTHON_CMD% simple_inference_server.py

pause

