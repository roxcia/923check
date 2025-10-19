#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
分析数据集标签信息
"""

import os
import re
from collections import Counter

def analyze_annotations():
    """分析标注文件"""
    annotations_dir = r"C:\Users\33305\Desktop\923check\models\annotations"
    
    if not os.path.exists(annotations_dir):
        print(f"❌ 标注目录不存在: {annotations_dir}")
        return False
    
    print(f"📁 标注目录: {annotations_dir}")
    
    # 统计所有类别
    all_classes = []
    file_count = 0
    
    for filename in os.listdir(annotations_dir):
        if filename.endswith('.txt'):
            file_path = os.path.join(annotations_dir, filename)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            parts = line.split(' ')
                            if len(parts) >= 2:
                                class_name = parts[1]
                                all_classes.append(class_name)
                file_count += 1
            except Exception as e:
                print(f"❌ 读取文件失败 {filename}: {e}")
    
    print(f"📊 处理了 {file_count} 个标注文件")
    
    if all_classes:
        # 统计类别
        class_counter = Counter(all_classes)
        print(f"\n🏷️ 数据集类别统计:")
        print(f"   总标注数量: {len(all_classes)}")
        print(f"   唯一类别数: {len(class_counter)}")
        
        print(f"\n📋 类别列表:")
        for i, (class_name, count) in enumerate(class_counter.most_common(), 1):
            print(f"   {i}: {class_name} (出现 {count} 次)")
        
        return True
    else:
        print("❌ 未找到任何标注信息")
        return False

def check_model_file():
    """检查模型文件"""
    model_path = r"C:\Users\33305\Desktop\923check\models\best.pt"
    
    if not os.path.exists(model_path):
        print(f"❌ 模型文件不存在: {model_path}")
        return False
    
    print(f"\n📁 模型文件: {model_path}")
    print(f"📏 文件大小: {os.path.getsize(model_path) / (1024*1024):.2f} MB")
    
    try:
        import torch
        print("🔍 正在分析模型文件...")
        
        # 尝试加载模型
        model = torch.load(model_path, map_location='cpu')
        
        print(f"   模型类型: {type(model)}")
        
        # 查找类别信息
        if hasattr(model, 'names'):
            print(f"\n🏷️ 模型类别信息:")
            for class_id, class_name in model.names.items():
                print(f"   {class_id}: {class_name}")
            return True
        elif hasattr(model, 'model') and hasattr(model.model, 'names'):
            print(f"\n🏷️ 模型类别信息:")
            for class_id, class_name in model.model.names.items():
                print(f"   {class_id}: {class_name}")
            return True
        else:
            print("❌ 未找到模型类别信息")
            return False
            
    except Exception as e:
        print(f"❌ 分析模型失败: {e}")
        return False

def main():
    print("🔍 数据集标签分析器")
    print("=" * 50)
    
    # 分析标注文件
    if analyze_annotations():
        print("\n✅ 数据集分析完成!")
    
    # 检查模型文件
    if check_model_file():
        print("\n✅ 模型分析完成!")
    
    print("\n💡 总结:")
    print("   1. 数据集中的类别名称是中文")
    print("   2. 模型中的类别ID是数字(1-7)")
    print("   3. 需要建立数字ID与中文名称的对应关系")

if __name__ == "__main__":
    main()

