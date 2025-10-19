@echo off
echo 启动安检系统应用（简化版）...
echo ========================================

cd /d "C:\Users\33305\Desktop\923check\923check"

echo 检查Java环境...
java -version
if %errorlevel% neq 0 (
    echo ❌ Java环境不可用
    pause
    exit /b 1
)

echo.
echo 编译项目...
mvn clean compile
if %errorlevel% neq 0 (
    echo ❌ 编译失败
    pause
    exit /b 1
)

echo.
echo 启动应用...
echo 📡 应用地址: http://localhost:8080
echo 🌐 前端地址: http://localhost:8080/frontend.html
echo.
echo 注意: 推理功能暂时不可用，但其他功能正常
echo.

java -cp "target/classes;target/dependency/*" com.securityxray.XrayBackendApplication

pause

