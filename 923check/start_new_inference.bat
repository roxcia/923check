@echo off
echo 启动新的推理服务器...
echo ========================================

cd /d "C:\Users\33305\Desktop\923check"

echo 检查Python环境...
python --version

echo.
echo 检查模型文件...
if exist "models\best.pt" (
    echo ✅ 模型文件存在
) else (
    echo ❌ 模型文件不存在
    pause
    exit /b 1
)

echo.
echo 启动推理服务器...
python inference_server.py

pause

