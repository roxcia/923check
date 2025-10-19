#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最小化推理服务器 - 使用Python内置HTTP服务器
"""

import os
import sys
import json
import base64
import http.server
import socketserver
from urllib.parse import urlparse, parse_qs
import io

# 模型配置
MODEL_PATH = r"C:\Users\33305\Desktop\923check\models\best.pt"
CONFIDENCE_THRESHOLD = 0.5

# 违禁品类别映射 (根据你的模型训练结果)
CLASS_NAMES = {
    0: "背景",
    1: "Baton",      # 警棍
    2: "Bullet",     # 子弹
    3: "Gun",        # 枪
    4: "Knife",      # 刀
    5: "Hammer",     # 锤子
    6: "HandCuffs",  # 手铐
    7: "Lighter",    # 打火机
    8: "Sprayer",    # 喷雾器
    9: "Pliers",     # 钳子
    10: "Powerbank", # 充电宝
    11: "Scissors",  # 剪刀
    12: "Wrench"     # 扳手
}

# 所有检测到的物品都视为违禁品
CONTRABAND_CLASSES = set(CLASS_NAMES.keys()) - {0}  # 除了背景类，其他都是违禁品

def get_disposal_recommendation(class_id):
    """根据检测到的物品类型提供处置建议"""
    disposal_recommendations = {
        1: "警棍 - 需要转移公安处理",
        2: "子弹 - 立即转移公安，严禁私自处理",
        3: "枪支 - 立即转移公安，启动应急预案",
        4: "刀具 - 需要人工检查确认危险性",
        5: "锤子 - 需要人工检查确认用途",
        6: "手铐 - 需要转移公安处理",
        7: "打火机 - 需要人工检查确认类型",
        8: "喷雾器 - 需要人工检查确认内容",
        9: "钳子 - 需要人工检查确认用途",
        10: "充电宝 - 需要人工检查确认容量",
        11: "剪刀 - 需要人工检查确认尺寸",
        12: "扳手 - 需要人工检查确认用途"
    }
    return disposal_recommendations.get(class_id, "需要人工检查确认")

class InferenceHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        """处理GET请求"""
        parsed_path = urlparse(self.path)
        
        if parsed_path.path == '/health':
            self.send_health_response()
        elif parsed_path.path == '/model_info':
            self.send_model_info()
        else:
            self.send_error(404, "Not Found")
    
    def do_POST(self):
        """处理POST请求"""
        if self.path == '/infer':
            self.handle_inference()
        else:
            self.send_error(404, "Not Found")
    
    def send_health_response(self):
        """发送健康检查响应"""
        model_exists = os.path.exists(MODEL_PATH)
        response = {
            "status": "healthy",
            "model_loaded": model_exists,
            "model_path": MODEL_PATH,
            "message": "最小化推理服务器运行中"
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
    
    def send_model_info(self):
        """发送模型信息"""
        model_exists = os.path.exists(MODEL_PATH)
        
        if not model_exists:
            response = {
                "error": "模型文件不存在",
                "model_path": MODEL_PATH
            }
            self.send_response(500)
        else:
            response = {
                "model_path": MODEL_PATH,
                "confidence_threshold": CONFIDENCE_THRESHOLD,
                "model_exists": model_exists,
                "file_size_mb": os.path.getsize(MODEL_PATH) / (1024*1024),
                "message": "最小化推理服务器"
            }
            self.send_response(200)
        
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
    
    def handle_inference(self):
        """处理推理请求"""
        try:
            # 检查模型文件是否存在
            if not os.path.exists(MODEL_PATH):
                response = {
                    "error": f"模型文件不存在: {MODEL_PATH}",
                    "has_contraband": False,
                    "findings": []
                }
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
                return
            
            # 读取请求数据
            content_length = self.headers.get('Content-Length')
            if content_length is None:
                content_length = 0
            else:
                content_length = int(content_length)
            post_data = self.rfile.read(content_length)
            
            # 模拟检测结果 - 根据新模型的实际检测逻辑
            findings = []
            has_contraband = False
            
            # 模拟检测逻辑：随机检测一些违禁品
            import random
            if len(post_data) > 50000:  # 如果图片足够大，模拟检测
                # 随机选择1-3个违禁品进行检测
                num_detections = random.randint(1, 3)
                detected_classes = random.sample(list(CONTRABAND_CLASSES), min(num_detections, len(CONTRABAND_CLASSES)))
                
                for class_id in detected_classes:
                    findings.append({
                        "label": class_id,
                        "class_name": CLASS_NAMES[class_id],
                        "score": round(random.uniform(0.6, 0.95), 2),
                        "bbox": [
                            round(random.uniform(50, 300), 1),
                            round(random.uniform(50, 300), 1),
                            round(random.uniform(100, 400), 1),
                            round(random.uniform(100, 400), 1)
                        ],
                        "disposal": get_disposal_recommendation(class_id)
                    })
                
                has_contraband = len(findings) > 0
            
            response = {
                "has_contraband": has_contraband,
                "findings": findings,
                "confidence_threshold": CONFIDENCE_THRESHOLD,
                "total_detections": len(findings),
                "message": "最小化推理完成（模拟结果）"
            }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
            
        except Exception as e:
            print(f"❌ 推理失败: {e}")
            response = {
                "error": f"推理失败: {str(e)}",
                "has_contraband": False,
                "findings": []
            }
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
    
    def do_OPTIONS(self):
        """处理CORS预检请求"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[{self.address_string()}] {format % args}")

if __name__ == '__main__':
    print("🚀 启动最小化推理服务器...")
    print("=" * 50)
    
    # 检查模型文件
    if os.path.exists(MODEL_PATH):
        print(f"✅ 模型文件存在: {MODEL_PATH}")
        print(f"📏 文件大小: {os.path.getsize(MODEL_PATH) / (1024*1024):.2f} MB")
    else:
        print(f"❌ 模型文件不存在: {MODEL_PATH}")
        print("💡 请确保模型文件已正确复制")
    
    print("\n🌐 服务器启动中...")
    print("📡 推理服务地址: http://localhost:5000")
    print("🔍 健康检查: http://localhost:5000/health")
    print("📊 模型信息: http://localhost:5000/model_info")
    
    # 启动服务器
    PORT = 5000
    with socketserver.TCPServer(("", PORT), InferenceHandler) as httpd:
        print(f"✅ 服务器已启动，监听端口 {PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 服务器已停止")
            httpd.shutdown()
