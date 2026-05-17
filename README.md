# YOLO11 Lung Cancer Detection

基于YOLOv11的肺部CT影像智能检测系统

[English](README.md) | [中文](README.zh-CN.md)

---

## 项目简介

本项目使用YOLOv11深度学习模型对肺部CT影像进行智能分析，自动检测三种病变类型：

- **结节 (Nodule)** - 肺部结节
- **癌症 (Cancer)** - 肺癌变区域
- **腺癌 (Adenocarcinoma)** - 肺腺癌

提供PySide6图形用户界面，支持图片和视频检测，并集成AI助手模块提供语音交互功能。

## 功能特性

- 肺部CT影像目标检测
- 图片批量检测
- 视频实时检测
- PySide6现代化图形界面
- AI语音助手（基于Whisper + Ollama）
- 自定义模型训练支持

## 系统要求

- Python 3.8+
- PyTorch 1.8+
- 8GB RAM (推荐16GB)
- NVIDIA GPU (推荐，支持CPU运行)

## 安装步骤

### 1. 克隆项目

```bash
git clone https://github.com/yourusername/yolo11-lung-cancer-detection.git
cd yolo11-lung-cancer-detection
```

### 2. 创建虚拟环境

```bash
python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 下载预训练模型

从Ultralytics官方下载YOLO11n预训练权重：

```bash
# 或在代码运行时自动下载
# 模型: https://github.com/ultralytics/assets/releases
```

将下载的 `yolo11n.pt` 文件放置项目根目录。

## 使用方法

### GUI模式

```bash
python app.py
```

界面操作：
1. 点击"影像智能分析"选择图片进行检测
2. 点击"实时影像流分析"选择视频进行实时检测
3. 点击"AI助手"启动语音交互模块

### 命令行检测

```bash
# 检测单张图片
python detect.py --source path/to/image.jpg

# 检测视频
python detect.py --source path/to/video.mp4

# 批量检测文件夹
python detect.py --source path/to/folder/
```

### 模型训练

```bash
python train.py --data data.yaml --epochs 50 --imgsz 640 --batch 4
```

## AI助手模块

AI助手提供语音交互功能，需额外配置：

```bash
cd ai
pip install -r ai/requirements.txt
```

确保本地运行Ollama服务：
```bash
ollama serve
```

## 项目结构

```
yolo11-lung-cancer-detection/
├── app.py              # PySide6 GUI主程序
├── main_window_ui.py   # Qt UI定义
├── train.py            # 训练脚本
├── detect.py           # 检测脚本
├── data.yaml           # 数据集配置
├── requirements.txt    # 项目依赖
├── ai/                 # AI助手模块
│   ├── ai_v1_0.py
│   ├── ch_text.py
│   └── UIProgram/
└── dataset/            # 数据集结构示例
    ├── train/
    └── val/
```

## 数据集格式

本项目使用YOLO格式数据集，数据集结构：

```
dataset/
├── train/
│   ├── images/         # 训练图片
│   └── labels/         # YOLO格式标签
└── val/
    ├── images/         # 验证图片
    └── labels/         # YOLO格式标签
```

### 类别定义

| 类别 | 说明 |
|------|------|
| 0 | nodule (结节) |
| 1 | cancer (癌症) |
| 2 | adenocarsinoma (腺癌) |

## 贡献指南

欢迎提交Issue和Pull Request。

1. Fork 本仓库
2. 创建新分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 致谢

- [Ultralytics YOLO11](https://github.com/ultralytics/ultralytics)
- [Whisper](https://github.com/openai/whisper)
- [Ollama](https://ollama.com/)
- [PySide6](https://doc.qt.io/qtforpython/)