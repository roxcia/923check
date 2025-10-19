#!/usr/bin/env python3
"""
简单的HTTP服务器，用于提供前端文件
避免file://协议的CORS问题
"""

import http.server
import socketserver
import webbrowser
import os
import sys

# 设置端口
PORT = 8000

# 切换到前端文件目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # 添加CORS头部
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        super().end_headers()

    def do_OPTIONS(self):
        # 处理预检请求
        self.send_response(200)
        self.end_headers()

if __name__ == "__main__":
    try:
        with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
            print(f"🚀 前端服务器启动成功！")
            print(f"📁 服务目录: {os.getcwd()}")
            print(f"🌐 访问地址: http://localhost:{PORT}/frontend.html")
            print(f"🔧 后端API: http://localhost:8080/api")
            print(f"⏹️  按 Ctrl+C 停止服务")
            print("=" * 50)
            
            # 自动打开浏览器
            webbrowser.open(f'http://localhost:{PORT}/frontend.html')
            
            # 启动服务器
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        sys.exit(0)
    except OSError as e:
        if e.errno == 10048:  # 端口被占用
            print(f"❌ 端口 {PORT} 已被占用，请尝试其他端口或关闭占用该端口的程序")
        else:
            print(f"❌ 启动服务器失败: {e}")
        sys.exit(1)
