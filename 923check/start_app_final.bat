@echo off
echo 启动安检系统应用（最终版）...
echo ========================================

cd /d "C:\Users\33305\Desktop\923check\923check"

echo 停止所有Java进程...
taskkill /f /im java.exe 2>nul

echo.
echo 清理和编译项目...
mvn clean compile
if %errorlevel% neq 0 (
    echo ❌ 编译失败
    pause
    exit /b 1
)

echo.
echo 打包项目...
mvn package -DskipTests
if %errorlevel% neq 0 (
    echo ❌ 打包失败
    pause
    exit /b 1
)

echo.
echo 启动应用...
echo 📡 应用地址: http://localhost:8080
echo 🌐 前端地址: http://localhost:8080/frontend.html
echo.

java -jar target/xray-backend-0.0.1-SNAPSHOT.jar

pause

