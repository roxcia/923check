#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
新的推理服务器 - 使用result文件夹中的模型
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

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
CORS(app)

# 模型配置
MODEL_PATH = r"C:\Users\33305\Desktop\923check\models\best.pt"
CONFIDENCE_THRESHOLD = 0.5
IOU_THRESHOLD = 0.7

# 全局变量存储模型
model = None

def load_model():
    """加载YOLO模型"""
    global model
    try:
        import torch
        from ultralytics import YOLO
        
        if not os.path.exists(MODEL_PATH):
            print(f"❌ 模型文件不存在: {MODEL_PATH}")
            return False
            
        print(f"📁 加载模型: {MODEL_PATH}")
        model = YOLO(MODEL_PATH)
        print("✅ 模型加载成功!")
        return True
        
    except ImportError as e:
        print(f"❌ 导入依赖失败: {e}")
        print("💡 请安装必要的依赖: pip install ultralytics torch")
        return False
    except Exception as e:
        print(f"❌ 加载模型失败: {e}")
        return False

def preprocess_image(image_data):
    """预处理图像"""
    try:
        # 如果是base64编码的图像
        if isinstance(image_data, str):
            image_data = base64.b64decode(image_data)
        
        # 转换为PIL图像
        image = Image.open(io.BytesIO(image_data))
        
        # 转换为RGB格式
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # 转换为numpy数组
        image_array = np.array(image)
        
        return image_array
        
    except Exception as e:
        print(f"❌ 图像预处理失败: {e}")
        return None

def postprocess_results(results):
    """后处理检测结果"""
    findings = []
    
    if results and len(results) > 0:
        result = results[0]  # 取第一个结果
        
        if hasattr(result, 'boxes') and result.boxes is not None:
            boxes = result.boxes
            
            for i in range(len(boxes)):
                # 获取边界框坐标
                box = boxes.xyxy[i].cpu().numpy()
                x1, y1, x2, y2 = box
                
                # 获取置信度
                confidence = boxes.conf[i].cpu().numpy()
                
                # 获取类别
                class_id = int(boxes.cls[i].cpu().numpy())
                
                # 获取类别名称
                class_name = model.names.get(class_id, f"class_{class_id}")
                
                # 只保留高置信度的检测结果
                if confidence >= CONFIDENCE_THRESHOLD:
                    finding = {
                        "class_id": class_id,
                        "class_name": class_name,
                        "confidence": float(confidence),
                        "bbox": {
                            "x1": float(x1),
                            "y1": float(y1),
                            "x2": float(x2),
                            "y2": float(y2)
                        }
                    }
                    findings.append(finding)
    
    return findings

@app.route('/health', methods=['GET'])
def health_check():
    """健康检查接口"""
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None,
        "model_path": MODEL_PATH
    })

@app.route('/infer', methods=['POST'])
def inference():
    """推理接口"""
    try:
        if model is None:
            return jsonify({
                "error": "模型未加载",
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
        
        # 预处理图像
        image_array = preprocess_image(image_data)
        if image_array is None:
            return jsonify({
                "error": "图像预处理失败",
                "has_contraband": False,
                "findings": []
            }), 400
        
        # 执行推理
        results = model(image_array, conf=CONFIDENCE_THRESHOLD, iou=IOU_THRESHOLD)
        
        # 后处理结果
        findings = postprocess_results(results)
        
        # 判断是否发现违禁品
        has_contraband = len(findings) > 0
        
        return jsonify({
            "has_contraband": has_contraband,
            "findings": findings,
            "confidence_threshold": CONFIDENCE_THRESHOLD,
            "total_detections": len(findings)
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
    if model is None:
        return jsonify({
            "error": "模型未加载"
        }), 500
    
    try:
        info = {
            "model_path": MODEL_PATH,
            "confidence_threshold": CONFIDENCE_THRESHOLD,
            "iou_threshold": IOU_THRESHOLD,
            "classes": model.names if hasattr(model, 'names') else {},
            "model_type": str(type(model))
        }
        return jsonify(info)
    except Exception as e:
        return jsonify({
            "error": f"获取模型信息失败: {str(e)}"
        }), 500

if __name__ == '__main__':
    print("🚀 启动新的推理服务器...")
    print("=" * 50)
    
    # 加载模型
    if load_model():
        print("\n✅ 服务器准备就绪!")
        print(f"📁 模型路径: {MODEL_PATH}")
        print(f"🎯 置信度阈值: {CONFIDENCE_THRESHOLD}")
        print(f"🔗 IOU阈值: {IOU_THRESHOLD}")
        print("\n🌐 服务器启动中...")
        
        app.run(host='0.0.0.0', port=5000, debug=False)
    else:
        print("\n❌ 服务器启动失败!")
        sys.exit(1)

