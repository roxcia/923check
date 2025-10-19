#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安检系统集成测试脚本
验证推理服务、后端服务和前端功能的集成效果
"""

import requests
import json
import time
import os
from PIL import Image
import io

def test_inference_service():
    """测试推理服务"""
    print("测试推理服务...")
    try:
        response = requests.get('http://localhost:9000/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("推理服务健康检查通过")
            print(f"   状态: {data.get('status', 'unknown')}")
            print(f"   模型加载: {data.get('model_loaded', False)}")
            print(f"   设备: {data.get('device', 'unknown')}")
            return True
        else:
            print(f"推理服务健康检查失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"推理服务连接失败: {e}")
        return False

def test_backend_service():
    """测试后端服务"""
    print("\n🔍 测试后端服务...")
    try:
        # 测试健康检查
        response = requests.get('http://localhost:8080/api/health', timeout=5)
        if response.status_code == 200:
            print("✅ 后端服务健康检查通过")
        else:
            print(f"❌ 后端服务健康检查失败: {response.status_code}")
            return False
            
        # 测试推理服务集成
        response = requests.get('http://localhost:8080/api/inference/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ 后端与推理服务集成正常")
            print(f"   推理服务状态: {data.get('status', 'unknown')}")
            return True
        else:
            print(f"❌ 后端与推理服务集成失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 后端服务连接失败: {e}")
        return False

def test_image_upload():
    """测试图片上传功能"""
    print("\n🔍 测试图片上传功能...")
    
    # 创建测试图片
    test_image = create_test_image()
    
    try:
        # 模拟用户注册
        register_data = {
            "username": "testuser",
            "password": "testpass"
        }
        
        response = requests.post('http://localhost:8080/api/auth/register', 
                               json=register_data, timeout=10)
        
        if response.status_code != 200:
            print("❌ 用户注册失败，跳过上传测试")
            return False
            
        # 获取token
        token_data = response.json()
        token = token_data.get('token')
        
        if not token:
            print("❌ 无法获取认证token")
            return False
            
        # 模拟机构设置（通过请求头）
        headers = {
            'Authorization': f'Bearer {token}',
            'X-Org-Code': 'TEST001'  # 模拟机构编码
        }
        
        # 上传图片
        files = {'file': ('test.jpg', test_image, 'image/jpeg')}
        response = requests.post('http://localhost:8080/api/images/upload', 
                               files=files, headers=headers, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ 图片上传成功")
            print(f"   检测结果: {'违禁品' if data.get('hasContraband') else '安全'}")
            print(f"   检测ID: {data.get('detectionId')}")
            print(f"   记录ID: {data.get('recordId')}")
            
            # 检查是否是降级处理
            if data.get('result', {}).get('fallback'):
                print("   ⚠️ 使用降级处理（推理服务可能不可用）")
            else:
                print("   ✅ 使用真实推理结果")
                
            return True
        else:
            print(f"❌ 图片上传失败: {response.status_code}")
            print(f"   错误信息: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 图片上传测试异常: {e}")
        return False

def create_test_image():
    """创建测试图片"""
    # 创建一个简单的测试图像
    img = Image.new('RGB', (640, 480), color='white')
    
    # 添加一些简单的图形作为测试
    from PIL import ImageDraw
    draw = ImageDraw.Draw(img)
    
    # 画一个矩形
    draw.rectangle([100, 100, 200, 200], fill='red', outline='black')
    draw.text((110, 150), "TEST", fill='white')
    
    # 保存到内存
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='JPEG')
    img_byte_arr.seek(0)
    
    return img_byte_arr

def test_database_records():
    """测试数据库记录"""
    print("\n🔍 测试数据库记录...")
    try:
        # 查询检测记录
        response = requests.get('http://localhost:8080/api/stats/records?orgCode=TEST001', timeout=10)
        
        if response.status_code == 200:
            records = response.json()
            print(f"✅ 数据库记录查询成功，共 {len(records)} 条记录")
            
            if records:
                latest_record = records[0]
                print(f"   最新记录ID: {latest_record.get('id')}")
                print(f"   检测状态: {latest_record.get('status')}")
                print(f"   检测时间: {latest_record.get('detectedAt')}")
                return True
            else:
                print("   ⚠️ 暂无检测记录")
                return True
        else:
            print(f"❌ 数据库记录查询失败: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 数据库记录测试异常: {e}")
        return False

def main():
    """主测试函数"""
    print("开始安检系统集成验证...")
    print("=" * 60)
    
    # 等待服务启动
    print("等待服务启动...")
    time.sleep(5)
    
    # 测试推理服务
    inference_ok = test_inference_service()
    
    # 测试后端服务
    backend_ok = test_backend_service()
    
    # 测试图片上传
    upload_ok = test_image_upload()
    
    # 测试数据库记录
    db_ok = test_database_records()
    
    # 总结
    print("\n" + "=" * 60)
    print("集成验证结果总结:")
    print(f"   推理服务: {'正常' if inference_ok else '异常'}")
    print(f"   后端服务: {'正常' if backend_ok else '异常'}")
    print(f"   图片上传: {'正常' if upload_ok else '异常'}")
    print(f"   数据库记录: {'正常' if db_ok else '异常'}")
    
    if inference_ok and backend_ok and upload_ok and db_ok:
        print("\n所有测试通过！系统集成成功！")
        print("\n下一步操作:")
        print("1. 打开前端页面: file:///C:/Users/33305/Desktop/923check/frontend.html")
        print("2. 设置机构编码并登录")
        print("3. 上传图片进行实际测试")
        return True
    else:
        print("\n部分测试失败，请检查相关服务状态")
        print("\n故障排除建议:")
        if not inference_ok:
            print("- 检查推理服务是否在9000端口运行")
        if not backend_ok:
            print("- 检查后端服务是否在8080端口运行")
        if not upload_ok:
            print("- 检查数据库连接和推理服务集成")
        if not db_ok:
            print("- 检查数据库连接和记录创建")
        return False

if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)
