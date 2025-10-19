#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试简化推理服务器
"""

import requests
import json
from PIL import Image
import io

def test_health():
    """测试健康检查"""
    try:
        response = requests.get("http://localhost:5000/health", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print("✅ 推理服务器健康检查通过")
            print(f"   状态: {data.get('status')}")
            print(f"   模型已加载: {data.get('model_loaded')}")
            print(f"   消息: {data.get('message')}")
            return True
        else:
            print(f"❌ 健康检查失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 健康检查异常: {e}")
        return False

def test_model_info():
    """测试模型信息"""
    try:
        response = requests.get("http://localhost:5000/model_info", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print("✅ 模型信息获取成功")
            print(f"   模型路径: {data.get('model_path')}")
            print(f"   文件大小: {data.get('file_size_mb', 0):.2f} MB")
            print(f"   置信度阈值: {data.get('confidence_threshold')}")
            return True
        else:
            print(f"❌ 获取模型信息失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 获取模型信息异常: {e}")
        return False

def test_inference():
    """测试推理接口"""
    try:
        # 创建一个测试图像
        test_image = Image.new('RGB', (640, 640), color='white')
        
        # 转换为字节流
        img_byte_arr = io.BytesIO()
        test_image.save(img_byte_arr, format='JPEG')
        img_byte_arr = img_byte_arr.getvalue()
        
        # 发送推理请求
        files = {'image': ('test.jpg', img_byte_arr, 'image/jpeg')}
        response = requests.post("http://localhost:5000/infer", files=files, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ 推理测试成功")
            print(f"   发现违禁品: {data.get('has_contraband')}")
            print(f"   检测数量: {data.get('total_detections')}")
            print(f"   消息: {data.get('message')}")
            return True
        else:
            print(f"❌ 推理测试失败: {response.status_code}")
            print(f"   错误信息: {response.text}")
            return False
    except Exception as e:
        print(f"❌ 推理测试异常: {e}")
        return False

def main():
    print("🧪 简化推理服务器测试")
    print("=" * 50)
    
    print("🔍 开始测试...")
    
    # 测试健康检查
    if not test_health():
        print("\n❌ 推理服务器未启动或不可用")
        print("💡 请先启动推理服务器: start_simple_server.bat")
        return
    
    print()
    
    # 测试模型信息
    test_model_info()
    
    print()
    
    # 测试推理
    test_inference()
    
    print("\n✅ 测试完成!")
    print("💡 如果所有测试都通过，可以启动主应用了")

if __name__ == "__main__":
    main()

