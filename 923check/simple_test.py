#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的安检系统集成测试
"""

import requests
import json
import time

def test_inference():
    """测试推理服务"""
    print("测试推理服务...")
    try:
        response = requests.get('http://localhost:9000/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("推理服务正常")
            print(f"状态: {data.get('status')}")
            print(f"模型加载: {data.get('model_loaded')}")
            return True
        else:
            print(f"推理服务异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"推理服务连接失败: {e}")
        return False

def test_backend():
    """测试后端服务"""
    print("\n测试后端服务...")
    try:
        response = requests.get('http://localhost:8080/api/health', timeout=5)
        if response.status_code == 200:
            print("后端服务正常")
            return True
        else:
            print(f"后端服务异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"后端服务连接失败: {e}")
        return False

def test_integration():
    """测试集成"""
    print("\n测试后端与推理服务集成...")
    try:
        response = requests.get('http://localhost:8080/api/inference/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("集成正常")
            print(f"推理服务状态: {data.get('status')}")
            return True
        else:
            print(f"集成异常: {response.status_code}")
            return False
    except Exception as e:
        print(f"集成测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("开始安检系统集成验证...")
    print("=" * 50)
    
    # 等待服务启动
    print("等待服务启动...")
    time.sleep(3)
    
    # 测试推理服务
    inference_ok = test_inference()
    
    # 测试后端服务
    backend_ok = test_backend()
    
    # 测试集成
    integration_ok = test_integration()
    
    # 总结
    print("\n" + "=" * 50)
    print("验证结果:")
    print(f"推理服务: {'正常' if inference_ok else '异常'}")
    print(f"后端服务: {'正常' if backend_ok else '异常'}")
    print(f"服务集成: {'正常' if integration_ok else '异常'}")
    
    if inference_ok and backend_ok and integration_ok:
        print("\n所有测试通过！系统集成成功！")
        print("\n下一步:")
        print("1. 打开前端: file:///C:/Users/33305/Desktop/923check/frontend.html")
        print("2. 设置机构编码并登录")
        print("3. 上传图片测试")
        return True
    else:
        print("\n部分测试失败，请检查服务状态")
        return False

if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)

