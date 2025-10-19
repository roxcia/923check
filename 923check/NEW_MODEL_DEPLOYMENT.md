# 新模型部署指南

## 概述
本指南说明如何部署和使用新的YOLO模型，该模型位于`result`文件夹中。

## 文件结构
```
923check/
├── models/                    # 新模型目录
│   ├── best.pt               # 最佳模型权重
│   ├── args.yaml             # 模型配置文件
│   └── class_mapping.txt     # 类别映射文件（自动生成）
├── inference_server.py       # 新的推理服务器
├── start_new_inference.bat   # 启动脚本
├── test_new_model.py         # 测试脚本
└── requirements.txt          # Python依赖
```

## 部署步骤

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动推理服务器
```bash
# 方法1: 使用批处理文件
start_new_inference.bat

# 方法2: 直接运行Python脚本
python inference_server.py
```

### 3. 测试模型
```bash
python test_new_model.py
```

### 4. 启动主应用
```bash
# 启动Spring Boot应用
cd 923check
mvn spring-boot:run
```

## 配置说明

### 模型配置
- **模型路径**: `C:\Users\33305\Desktop\923check\models\best.pt`
- **置信度阈值**: 0.5
- **IOU阈值**: 0.7
- **推理端口**: 5000

### 应用配置
- **推理服务URL**: `http://localhost:5000`
- **超时时间**: 30秒
- **最大文件大小**: 50MB

## API接口

### 健康检查
```
GET /health
```

### 模型信息
```
GET /model_info
```

### 推理接口
```
POST /infer
Content-Type: multipart/form-data
参数: image (文件)
```

## 故障排除

### 1. 模型加载失败
- 检查模型文件是否存在
- 确认PyTorch和ultralytics已正确安装
- 查看控制台错误信息

### 2. 推理服务不可用
- 确认推理服务器已启动
- 检查端口5000是否被占用
- 查看防火墙设置

### 3. 检测结果异常
- 检查图像格式和大小
- 调整置信度阈值
- 查看模型类别映射

## 性能优化

### 1. GPU加速
如果系统有NVIDIA GPU，可以安装CUDA版本的PyTorch：
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### 2. 批处理推理
对于大量图像，可以实现批处理推理以提高效率。

### 3. 模型量化
可以使用模型量化技术减少内存占用和提高推理速度。

## 监控和维护

### 1. 日志监控
- 推理服务器日志
- 应用服务器日志
- 错误日志分析

### 2. 性能监控
- 推理时间统计
- 内存使用情况
- 并发处理能力

### 3. 模型更新
- 定期检查模型性能
- 根据新数据重新训练
- 版本管理和回滚

## 联系支持
如有问题，请检查：
1. 日志文件
2. 系统资源使用情况
3. 网络连接状态
4. 模型文件完整性

