# 安检系统部署指南

本指南将帮助您完整部署安检系统，包括后端服务、推理服务和前端界面。

## 系统架构

```
安检系统
├── 前端 (frontend.html)
├── 后端服务 (Spring Boot)
│   ├── 用户认证
│   ├── 图片上传
│   ├── 检测记录管理
│   └── 推理服务调用
└── 推理服务 (Python Flask)
    ├── YOLO模型加载
    ├── 图像预处理
    ├── 对象检测
    └── 结果返回
```

## 部署步骤

### 1. 环境准备

#### 后端环境
- Java 17+
- Maven 3.6+
- MySQL 8.0+

#### 推理服务环境
- Python 3.8+
- PyTorch
- OpenCV
- Flask

### 2. 数据库配置

1. 创建数据库：
```sql
CREATE DATABASE xray_security;
```

2. 修改 `application.yml` 中的数据库连接信息：
```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/xray_security?useSSL=false&serverTimezone=UTC&characterEncoding=utf8&allowPublicKeyRetrieval=true
    username: your_username
    password: your_password
```

### 3. 启动推理服务

1. 进入推理服务目录：
```bash
cd C:\Users\33305\Desktop\yolo\llll
```

2. 安装Python依赖：
```bash
pip install -r requirements.txt
```

3. 启动推理服务：
```bash
# Windows
start_inference_service.bat

# 或手动启动
python inference_server.py
```

4. 验证推理服务：
```bash
python test_inference.py
```

### 4. 启动后端服务

1. 进入后端项目目录：
```bash
cd C:\Users\33305\Desktop\923check\923check
```

2. 编译并启动：
```bash
mvn spring-boot:run
```

3. 验证后端服务：
- 访问 http://localhost:8080/api/health
- 访问 http://localhost:8080/api/inference/health

### 5. 启动前端

1. 打开浏览器访问：
```
file:///C:/Users/33305/Desktop/923check/frontend.html
```

2. 或使用HTTP服务器：
```bash
# 使用Python简单服务器
python -m http.server 8000
# 然后访问 http://localhost:8000/frontend.html
```

## 系统测试

### 1. 完整功能测试

1. **机构设置**
   - 添加机构编码
   - 验证机构信息显示

2. **用户注册/登录**
   - 注册新用户
   - 值班员登录

3. **图片上传检测**
   - 上传测试图片
   - 查看检测结果
   - 验证推理服务状态

4. **处置操作**
   - 选择处置方式
   - 查看处置记录

5. **记录查询**
   - 按日期查询记录
   - 查看检测历史

### 2. 推理服务测试

运行测试脚本：
```bash
cd C:\Users\33305\Desktop\yolo\llll
python test_inference.py
```

### 3. 故障排除

#### 推理服务问题
- 检查模型文件是否存在
- 检查Python依赖是否正确安装
- 检查端口9000是否被占用

#### 后端服务问题
- 检查数据库连接
- 检查推理服务是否可访问
- 查看后端日志

#### 前端问题
- 检查浏览器控制台错误
- 检查网络请求是否正常
- 验证API端点是否可访问

## 生产环境部署

### 1. 推理服务部署

#### 使用Docker（推荐）
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 9000

CMD ["python", "inference_server.py"]
```

#### 使用systemd服务
```ini
[Unit]
Description=Security X-ray Inference Service
After=network.target

[Service]
Type=simple
User=inference
WorkingDirectory=/opt/inference
ExecStart=/usr/bin/python3 inference_server.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### 2. 后端服务部署

#### 使用Docker
```dockerfile
FROM openjdk:17-jdk-slim

WORKDIR /app
COPY target/*.jar app.jar
EXPOSE 8080

CMD ["java", "-jar", "app.jar"]
```

#### 使用systemd服务
```ini
[Unit]
Description=Security X-ray Backend Service
After=network.target

[Service]
Type=simple
User=backend
WorkingDirectory=/opt/backend
ExecStart=/usr/bin/java -jar app.jar
Restart=always

[Install]
WantedBy=multi-user.target
```

### 3. 反向代理配置

使用Nginx作为反向代理：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location /api/ {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /inference/ {
        proxy_pass http://localhost:9000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location / {
        root /var/www/html;
        index frontend.html;
    }
}
```

## 监控和维护

### 1. 日志监控

- 后端日志：`logs/application.log`
- 推理服务日志：控制台输出
- 系统日志：`/var/log/syslog`

### 2. 性能监控

- CPU使用率
- 内存使用率
- 磁盘空间
- 网络连接数

### 3. 定期维护

- 清理临时文件
- 更新依赖包
- 备份数据库
- 检查模型性能

## 安全注意事项

1. **网络安全**
   - 使用HTTPS
   - 配置防火墙
   - 限制访问IP

2. **数据安全**
   - 加密敏感数据
   - 定期备份
   - 访问控制

3. **模型安全**
   - 保护模型文件
   - 限制模型访问
   - 监控异常使用

## 故障恢复

### 1. 推理服务故障
- 自动重启机制
- 降级处理
- 备用模型

### 2. 后端服务故障
- 数据库连接池
- 缓存机制
- 负载均衡

### 3. 数据恢复
- 数据库备份
- 文件备份
- 配置备份
