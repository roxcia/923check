#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
查看YOLO模型的类别信息
"""

import sys
import os

def check_model_classes():
    """检查模型类别信息"""
    try:
        # 添加路径
        model_path = r"C:\Users\33305\Desktop\923check\models\best.pt"
        
        if not os.path.exists(model_path):
            print(f"❌ 模型文件不存在: {model_path}")
            return False
            
        print(f"📁 模型文件路径: {model_path}")
        print(f"📏 文件大小: {os.path.getsize(model_path) / (1024*1024):.2f} MB")
        
        # 尝试加载模型
        try:
            import torch
            print("\n🔍 正在加载模型...")
            model = torch.load(model_path, map_location='cpu')
            
            print("\n📊 模型信息:")
            print(f"   类型: {type(model)}")
            
            # 检查是否有类别信息
            if hasattr(model, 'names'):
                print(f"\n🏷️ 类别名称映射:")
                for class_id, class_name in model.names.items():
                    print(f"   {class_id}: {class_name}")
                return True
            elif hasattr(model, 'model') and hasattr(model.model, 'names'):
                print(f"\n🏷️ 类别名称映射:")
                for class_id, class_name in model.model.names.items():
                    print(f"   {class_id}: {class_name}")
                return True
            else:
                print("\n❌ 未找到类别信息")
                print("   尝试其他方法...")
                
                # 尝试查看模型结构
                if hasattr(model, 'model'):
                    print(f"   模型结构: {type(model.model)}")
                    if hasattr(model.model, 'names'):
                        print(f"   类别数量: {len(model.model.names)}")
                        for class_id, class_name in model.model.names.items():
                            print(f"   {class_id}: {class_name}")
                        return True
                
                return False
                
        except Exception as e:
            print(f"❌ 加载模型失败: {e}")
            return False
            
    except Exception as e:
        print(f"❌ 检查模型失败: {e}")
        return False

def check_dataset_labels():
    """检查数据集标签文件"""
    print("\n🔍 检查数据集标签文件...")
    
    # 常见的数据集标签文件位置
    possible_paths = [
        r"C:\Users\33305\Desktop\923check\models\classes.txt",
        r"C:\Users\33305\Desktop\923check\models\names.txt",
        r"C:\Users\33305\Desktop\923check\models\labels.txt",
        r"C:\Users\33305\Desktop\923check\models\class_mapping.txt"
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            print(f"✅ 找到标签文件: {path}")
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    print(f"   类别数量: {len(lines)}")
                    print("   类别列表:")
                    for i, line in enumerate(lines):
                        print(f"   {i}: {line.strip()}")
                return True
            except Exception as e:
                print(f"❌ 读取标签文件失败: {e}")
    
    print("❌ 未找到标签文件")
    return False

def main():
    print("🔍 YOLO模型类别信息查看器")
    print("=" * 50)
    
    # 检查模型类别
    if check_model_classes():
        print("\n✅ 成功获取模型类别信息!")
    else:
        print("\n❌ 无法从模型获取类别信息")
        
        # 尝试从数据集文件获取
        if check_dataset_labels():
            print("\n✅ 从数据集文件获取类别信息!")
        else:
            print("\n❌ 无法获取类别信息")
            print("\n💡 建议:")
            print("   1. 检查模型文件是否完整")
            print("   2. 查看是否有classes.txt或names.txt文件")
            print("   3. 联系模型提供者获取类别信息")

if __name__ == "__main__":
    main()

