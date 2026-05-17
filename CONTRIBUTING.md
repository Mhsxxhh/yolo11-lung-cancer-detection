# 贡献指南

感谢您对本项目的兴趣！我们欢迎各种形式的贡献。

## 开发环境设置

1. Fork 本仓库
2. 克隆您的Fork
3. 创建虚拟环境
4. 安装开发依赖

```bash
git clone https://github.com/yourusername/yolo11-lung-cancer-detection.git
cd yolo11-lung-cancer-detection
python -m venv venv
source venv/bin/activate  # 或 venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## 代码规范

- 遵循PEP 8代码风格
- 使用有意义的变量和函数名
- 为公共函数添加docstring
- 保持代码简洁和可读性

## 提交规范

- 使用清晰的提交信息
- 标题不超过50字符
- 详细说明body，每行不超过72字符

## Pull Request流程

1. 创建新分支 (`git checkout -b feature/amazing-feature`)
2. 进行开发并测试
3. 提交代码 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request
6. 等待审核

## 问题反馈

请通过GitHub Issues提交：
- Bug报告
- 功能请求
- 文档改进

## 测试

在提交前请确保代码可以正常运行：

```bash
# 测试GUI
python app.py

# 测试训练
python train.py --epochs 1
```