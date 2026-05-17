import sys
import os
import subprocess
from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt, Signal)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
                           QFont, QFontDatabase, QGradient, QIcon,
                           QImage, QKeySequence, QLinearGradient, QPainter,
                           QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QLabel, QMainWindow,
                               QPushButton, QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1400, 700)

        # 主窗口样式优化（改为图片背景）
        MainWindow.setStyleSheet("""
            QMainWindow {
                background-image: url('E:/BaiduNetdiskDownload/yolov11源代码/ultralytics-8.3.2/1.jpg');  /* 替换为你的图片路径 */
                background-repeat: no-repeat;
                background-position: center;
                background-attachment: fixed;
                background-size: cover;
                border: 2px solid #42A5F5;
                border-radius: 20px;
                box-shadow: 0 12px 40px rgba(74,144,226,0.2);
            }
        """)

        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet("background: transparent;")

        # 输入标签样式优化（增加透明度确保可读性）
        self.input = QLabel(self.centralwidget)
        self.input.setObjectName(u"input")
        self.input.setGeometry(QRect(50, 80, 620, 480))
        self.input.setStyleSheet("""
            QLabel {
                border: 2px solid #42A5F5;
                border-radius: 25px;
                background: rgba(255, 255, 255, 0.2);  /* 降低透明度适配图片背景 */
                backdrop-filter: blur(15px);
                font: 24px 'Segoe UI';
                color: #212121;
                box-shadow: 0 6px 12px rgba(0,0,0,0.08),
                            inset 0 -4px 12px rgba(255,255,255,0.15);
            }
        """)
        self.input.setAlignment(Qt.AlignCenter)

        # 输出标签样式优化（继承并增强效果）
        self.output = QLabel(self.centralwidget)
        self.output.setObjectName(u"output")
        self.output.setGeometry(QRect(710, 80, 650, 480))
        self.output.setStyleSheet(self.input.styleSheet() + """
            QLabel {
                border: 2px solid #42A5F5;
                color: #212121;
                background: rgba(255, 255, 255, 0.15);  /* 进一步降低透明度 */
            }
        """)
        self.output.setAlignment(Qt.AlignCenter)

        # 分隔线优化（增加对比度）
        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setGeometry(QRect(690, 120, 4, 440))
        self.line.setFrameShape(QFrame.VLine)
        self.line.setFrameShadow(QFrame.Sunken)
        self.line.setStyleSheet("""
            QFrame {
                border-style: none;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #42A5F588,
                    stop:0.5 #4CAF5088,
                    stop:1 #42A5F588);
                width: 4px;
                animation: dnaFlow 4s linear infinite;
            }
            @keyframes dnaFlow {
                0% { opacity: 0.6; transform: scaleY(1); }
                50% { opacity: 0.9; transform: scaleY(1.2); }
                100% { opacity: 0.6; transform: scaleY(1); }
            }
        """)

        # 按钮样式优化（增加背景对比度）
        self.det_image = QPushButton(self.centralwidget)
        self.det_image.setObjectName(u"det_image")
        self.det_image.setGeometry(QRect(300, 590, 300, 50))
        self.det_image.setStyleSheet("""
            QPushButton {
                background: qradialgradient(
                    cx:0.3, cy:-0.4,
                    fx:0.3, fy:-0.4,
                    radius:1.35,
                    stop:0 #42A5F5,
                    stop:1 #2196F3
                );
                color: white;
                border-radius: 25px;
                font: 18px 'Segoe UI';
                padding: 15px;
                transition: all 0.4s cubic-bezier(0.25, 0.8, 0.5, 1);
                box-shadow: 0 6px 20px rgba(66,165,245,0.4);
            }
            QPushButton:hover {
                background: qradialgradient(
                    cx:0.3, cy:-0.4,
                    fx:0.3, fy:-0.4,
                    radius:1.35,
                    stop:0 #2196F3,
                    stop:1 #1976D2
                );
                transform: translateY(-3px) scale(1.02);
                box-shadow: 0 8px 24px rgba(66,165,245,0.5);
            }
            QPushButton:pressed {
                background: qradialgradient(
                    cx:0.3, cy:-0.4,
                    fx:0.3, fy:-0.4,
                    radius:1.35,
                    stop:0 #1976D2,
                    stop:1 #1565C0
                );
                box-shadow: 0 4px 16px rgba(66,165,245,0.3);
            }
        """)

        # 视频分析按钮优化（保持原有样式）
        self.det_video = QPushButton(self.centralwidget)
        self.det_video.setObjectName(u"det_video")
        self.det_video.setGeometry(QRect(810, 590, 300, 50))
        self.det_video.setStyleSheet(self.det_image.styleSheet().replace(
            '#42A5F5', '#4CAF50').replace(
            '#2196F3', '#43A047').replace(
            '#1976D2', '#388E3C').replace(
            '#1565C0', '#2E7D32').replace(
            'rgba(66,165,245', 'rgba(76,175,80'))

        # 新增AI助手按钮
        self.ai_assistant = QPushButton(self.centralwidget)
        self.ai_assistant.setGeometry(QRect(650, 590, 120, 50))
        self.ai_assistant.setStyleSheet("""
                    QPushButton {
                        background: qradialgradient(
                            cx:0.3, cy:-0.4,
                            fx:0.3, fy:-0.4,
                            radius:1.35,
                            stop:0 #9C27B0,
                            stop:1 #7B1FA2
                        );
                        color: white;
                        border-radius: 25px;
                        font: 18px 'Segoe UI';
                        padding: 15px;
                        transition: all 0.4s cubic-bezier(0.25, 0.8, 0.5, 1);
                        box-shadow: 0 6px 20px rgba(156,39,176,0.4);
                    }
                    QPushButton:hover {
                        background: qradialgradient(
                            cx:0.3, cy:-0.4,
                            fx:0.3, fy:-0.4,
                            radius:1.35,
                            stop:0 #7B1FA2,
                            stop:1 #6A1B9A
                        );
                        transform: translateY(-3px) scale(1.02);
                        box-shadow: 0 8px 24px rgba(156,39,176,0.5);
                    }
                    QPushButton:pressed {
                        background: qradialgradient(
                            cx:0.3, cy:-0.4,
                            fx:0.3, fy:-0.4,
                            radius:1.35,
                            stop:0 #6A1B9A,
                            stop:1 #512DA8
                        );
                        box-shadow: 0 4px 16px rgba(156,39,176,0.3);
                    }
                """)
        self.ai_assistant.setText("🤖 AI助手")
        self.ai_assistant.clicked.connect(self.open_ai_window)

        # 标题标签优化（增加背景遮罩）
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(450, 20, 500, 60))
        self.label.setStyleSheet("""
            QLabel {
                font: 32px 'Segoe UI Bold';
                color: #212121;
                background: rgba(255, 255, 255, 0.3);  /* 添加半透明背景 */
                backdrop-filter: blur(10px);
                text-shadow: 0 2px 4px rgba(76,175,80,0.4);
                animation: titleGlow 3s ease-in-out infinite;
            }
            @keyframes titleGlow {
                0%, 100% { text-shadow: 0 2px 4px rgba(76,175,80,0.4); }
                50% { text-shadow: 0 4px 8px rgba(76,175,80,0.6); }
            }
        """)
        self.label.setAlignment(Qt.AlignCenter)

        MainWindow.setCentralWidget(self.centralwidget)

        # 状态栏优化（增加背景透明度）
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        self.statusbar.setStyleSheet("""
            QStatusBar {
                background: rgba(187, 222, 251, 0.8);  /* 半透明背景 */
                border-top: 1px solid #42A5F5;
                color: #212121;
                font: 14px 'Segoe UI';
                padding: 12px 24px;
            }
            QStatusBar::before {
                content: url('data:image/svg+xml;utf8,<svg viewBox="0 0 24 24" fill="%2342A5F5" xmlns="http://www.w3.org/2000/svg"><path d="M3.5 18.97l1.35 1.35 1.42-1.42-1.35-1.35-1.42 1.42zm19.71-7.21l-1.42-1.42-6.3 6.3-4.71-4.71-1.42 1.42 4.71 4.71-6.3 6.3 1.42 1.42 6.3-6.3 4.71 4.71 1.42-1.42-4.71-4.71 6.3-6.3z"/></svg>');
                position: absolute;
                left: 12px;
                top: 50%;
                transform: translateY(-50%);
                width: 24px;
                height: 24px;
                opacity: 0.8;
            }
        """)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QMetaObject.connectSlotsByName(MainWindow)

    def open_ai_window(self):
        """以独立进程启动PyQt5窗口"""
        try:
            # 获取当前脚本的绝对路径
            current_dir = os.path.dirname(os.path.abspath(__file__))
            ai_script = os.path.join(current_dir, "ai", "ai_v1_0.py")

            # 验证文件是否存在
            if not os.path.exists(ai_script):
                raise FileNotFoundError(f"AI窗口脚本未找到: {ai_script}")

            # 启动独立进程（使用相同的Python解释器）
            self.ai_process = subprocess.Popen([
                sys.executable,
                ai_script,
                # 可添加其他参数（如需要）
            ])

            # 在状态栏显示启动成功信息
            self.statusbar.showMessage("AI助手窗口已启动", 3000)

        except Exception as e:
            # 错误处理
            print(f"启动AI窗口失败: {str(e)}")
            self.statusbar.showMessage(f"启动失败: {str(e)}", 5000)
    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"智能医学影像分析系统", None))
        self.input.setText(QCoreApplication.translate("MainWindow", u"原始影像\n[支持CT]", None))
        self.output.setText(
            QCoreApplication.translate("MainWindow", u"智能分析结果\n[结节,癌症,腺癌检测]", None))
        self.det_image.setText(QCoreApplication.translate("MainWindow", u"🔍 影像智能分析", None))
        self.det_video.setText(QCoreApplication.translate("MainWindow", u"🎥 实时影像流分析", None))
        self.ai_assistant.setText("🤖 AI助手")
        self.label.setText(
            QCoreApplication.translate("MainWindow", u"基于YOLOv11的肺部智能检测系统", None))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())