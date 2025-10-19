#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化的推理服务器 - 不依赖复杂库
"""

import os
import sys
import json
import base64
from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from PIL import Image
import io

app = Flask(__name__)
CORS(app)

# 模型配置
MODEL_PATH = r"C:\Users\33305\Desktop\923check\models\best.pt"
CONFIDENCE_THRESHOLD = 0.5

@app.route('/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    model_exists = os.path.exists(MODEL_PATH)
    return jsonify({
        "status": "healthy",
        "model_loaded": model_exists,
        "model_path": MODEL_PATH,
        "message": "简化推理服务器运行中"
    })

@app.route('/infer', methods=['POST'])
def inference():
    """推理接口 - 简化版本"""
    try:
        # 检查模型文件是否存在
        if not os.path.exists(MODEL_PATH):
            return jsonify({
                "error": f"模型文件不存在: {MODEL_PATH}",
                "has_contraband": False,
                "findings": []
            }), 500
        
        # 获取图像数据
        if 'image' not in request.files:
            return jsonify({
                "error": "未找到图像文件",
                "has_contraband": False,
                "findings": []
            }), 400
        
        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({
                "error": "未选择图像文件",
                "has_contraband": False,
                "findings": []
            }), 400
        
        # 读取图像数据
        image_data = image_file.read()
        
        # 简化的处理 - 模拟检测结果
        # 在实际环境中，这里会调用YOLO模型进行推理
        findings = []
        has_contraband = False
        
        # 模拟检测逻辑（实际应用中需要替换为真实的模型推理）
        if len(image_data) > 100000:  # 如果图像较大，模拟检测到违禁品
            findings = [{
                "class_id": 1,
                "class_name": "违禁品",
                "confidence": 0.85,
                "bbox": {
                    "x1": 100.0,
                    "y1": 100.0,
                    "x2": 200.0,
                    "y2": 200.0
                }
            }]
            has_contraband = True
        
        return jsonify({
            "has_contraband": has_contraband,
            "findings": findings,
            "confidence_threshold": CONFIDENCE_THRESHOLD,
            "total_detections": len(findings),
            "message": "简化推理完成（模拟结果）"
        })
        
    except Exception as e:
        print(f"❌ 推理失败: {e}")
        return jsonify({
            "error": f"推理失败: {str(e)}",
            "has_contraband": False,
            "findings": []
        }), 500

@app.route('/model_info', methods=['GET'])
def model_info():
    """获取模型信息"""
    model_exists = os.path.exists(MODEL_PATH)
    
    if not model_exists:
        return jsonify({
            "error": "模型文件不存在",
            "model_path": MODEL_PATH
        }), 500
    
    try:
        info = {
            "model_path": MODEL_PATH,
            "confidence_threshold": CONFIDENCE_THRESHOLD,
            "model_exists": model_exists,
            "file_size_mb": os.path.getsize(MODEL_PATH) / (1024*1024) if model_exists else 0,
            "message": "简化推理服务器"
        }
        return jsonify(info)
    except Exception as e:
        return jsonify({
            "error": f"获取模型信息失败: {str(e)}"
        }), 500

if __name__ == '__main__':
    print("🚀 启动简化推理服务器...")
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
    
    app.run(host='0.0.0.0', port=5000, debug=False)

