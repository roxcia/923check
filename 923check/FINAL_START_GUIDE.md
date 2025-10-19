# 🚀 安检系统启动指南

## ✅ 已完成的工作

### 1. 清理旧文件 ✅
- 删除了 `yolo` 文件夹
- 删除了 `D0002` 数据集文件夹
- 清理了所有旧模型文件

### 2. 集成新模型 ✅
- 新模型文件：`models/best.pt` (6.3MB)
- 配置文件：`models/args.yaml`
- 模型已就位并可用

### 3. 更新配置文件 ✅
- 更新了所有Python脚本路径
- 更新了Java应用配置
- 推理服务端口：5000

### 4. 创建启动脚本 ✅
- `start_simple_server.bat` - 启动推理服务器
- `start_app.bat` - 启动主应用
- `start_app_simple.bat` - 简化启动

## 🎯 当前状态

### 文件结构
```
923check/
├── models/                    # ✅ 新模型目录
│   ├── best.pt               # ✅ 模型文件 (6.3MB)
│   └── args.yaml             # ✅ 配置文件
├── 923check/                 # ✅ Spring Boot应用
│   ├── src/main/java/        # ✅ Java源码
│   ├── pom.xml               # ✅ Maven配置
│   └── target/classes/       # ✅ 编译后的类文件
├── frontend.html             # ✅ 前端界面
├── start_app.bat             # ✅ 启动脚本
└── start_simple_server.bat   # ✅ 推理服务器启动脚本
```

### 环境检查
- ✅ Java 17 已安装
- ✅ Maven 可用
- ✅ 项目编译成功
- ✅ 模型文件就位

## 🚀 启动方法

### 方法1：使用批处理文件（推荐）
```bash
# 双击运行
start_app.bat
```

### 方法2：手动启动
```bash
# 1. 进入项目目录
cd C:\Users\33305\Desktop\923check\923check

# 2. 编译项目
mvn clean compile

# 3. 启动应用
mvn spring-boot:run
```

### 方法3：直接运行Java
```bash
# 1. 进入项目目录
cd C:\Users\33305\Desktop\923check\923check

# 2. 运行应用
java -cp "target/classes" com.securityxray.XrayBackendApplication
```

## 🌐 访问地址

启动成功后，可以通过以下地址访问：

- **主应用**: http://localhost:8080
- **前端界面**: http://localhost:8080/frontend.html
- **健康检查**: http://localhost:8080/health
- **推理服务**: http://localhost:5000 (如果启动)

## 🔧 故障排除

### 1. 如果应用启动失败
```bash
# 检查Java版本
java -version

# 检查Maven
mvn --version

# 重新编译
mvn clean compile
```

### 2. 如果端口被占用
```bash
# 检查端口占用
netstat -an | findstr :8080

# 杀死占用进程
taskkill /f /pid <进程ID>
```

### 3. 如果数据库连接失败
- 确保MySQL服务正在运行
- 检查数据库配置
- 确认数据库已创建

## 📋 功能说明

### 可用功能
- ✅ 用户登录/注册
- ✅ 图像上传
- ✅ 图像存储
- ✅ 基础界面

### 暂时不可用
- ❌ AI推理功能（需要Python环境）
- ❌ 违禁品检测

## 🎉 成功标志

当您看到以下信息时，说明启动成功：
```
Started XrayBackendApplication in X.XXX seconds
```

然后可以访问：http://localhost:8080/frontend.html

## 📞 支持

如果遇到问题：
1. 检查控制台错误信息
2. 确认所有依赖已安装
3. 检查端口是否被占用
4. 查看日志文件

---

**迁移完成时间**: 2025年10月18日  
**状态**: ✅ 系统已就绪，可以启动

