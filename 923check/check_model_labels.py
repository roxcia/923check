#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLO模型标签信息查看器
"""

import requests
import json
import sys
import os

def check_inference_service():
    """检查推理服务状态"""
    try:
        response = requests.get('http://localhost:9000/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ 推理服务运行正常")
            print(f"   模型加载状态: {data.get('model_loaded', '未知')}")
            print(f"   设备: {data.get('device', '未知')}")
            return True
        else:
            print(f"❌ 推理服务响应异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 推理服务连接失败: {e}")
        return False

def get_model_info():
    """获取模型信息"""
    try:
        # 创建一个测试图片（1x1像素的白色图片）
        from PIL import Image
        import io
        
        # 创建测试图片
        test_image = Image.new('RGB', (100, 100), color='white')
        img_byte_arr = io.BytesIO()
        test_image.save(img_byte_arr, format='PNG')
        img_byte_arr = img_byte_arr.getvalue()
        
        # 发送测试请求
        files = {'image': ('test.png', img_byte_arr, 'image/png')}
        response = requests.post('http://localhost:9000/infer', files=files, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print("\n📊 模型检测信息:")
            print(f"   检测到对象数量: {data.get('total_detections', 0)}")
            print(f"   置信度阈值: {data.get('confidence_threshold', 0.5)}")
            print(f"   是否有违禁品: {data.get('has_contraband', False)}")
            
            if 'findings' in data and data['findings']:
                print("\n🏷️ 检测到的标签:")
                for i, finding in enumerate(data['findings'], 1):
                    print(f"   {i}. 标签: {finding.get('label', '未知')}")
                    print(f"      置信度: {finding.get('score', 0):.3f}")
                    print(f"      边界框: {finding.get('bbox', [])}")
                    print(f"      处置建议: {finding.get('disposal', '未知')}")
                    print()
            else:
                print("   未检测到任何对象")
                
            return True
        else:
            print(f"❌ 推理请求失败: {response.status_code}")
            print(f"   错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 获取模型信息失败: {e}")
        return False

def main():
    print("🔍 YOLO模型标签信息查看器")
    print("=" * 50)
    
    # 检查推理服务
    if not check_inference_service():
        print("\n请确保推理服务正在运行:")
        print("cd C:\\Users\\33305\\Desktop\\yolo\\llll")
        print("python simple_inference_server.py")
        return
    
    # 获取模型信息
    if get_model_info():
        print("\n✅ 模型信息获取成功!")
        print("\n💡 提示:")
        print("   - 使用 view_labels.html 可以上传图片查看具体标签")
        print("   - 标签信息包括对象类别、置信度、位置和处置建议")
    else:
        print("\n❌ 无法获取模型信息")

if __name__ == "__main__":
    main()


