@echo off
echo 启动简化Web服务器...
echo ========================================

cd /d "C:\Users\33305\Desktop\923check"

echo 启动Python HTTP服务器...
echo 📡 服务器地址: http://localhost:8080
echo 🌐 前端地址: http://localhost:8080/frontend.html
echo.

python -m http.server 8080

pause

