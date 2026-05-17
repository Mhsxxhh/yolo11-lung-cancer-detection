# -*- coding: utf-8 -*-
from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(820, 700)
        Form.setMinimumSize(QtCore.QSize(820, 700))
        Form.setMaximumSize(QtCore.QSize(1600, 1200))

        # 统一背景样式
        Form.setStyleSheet("""
            QWidget {
                background: qlineargradient(
                    x1:0.5, y1:0, x2:0.5, y2:1,
                    stop:0 #F7FAFC,
                    stop:1 #EDF2F7
                );
                font-family: '微软雅黑';
            }
        """)

        # 主对话区域（增强版）
        self.text_1 = QtWidgets.QTextEdit(Form)
        self.text_1.setGeometry(QtCore.QRect(20, 20, 780, 480))
        self.text_1.setStyleSheet("""
            QTextEdit {
                background: #E3F2FD;
                background-image: url("data:image/svg+xml,<svg viewBox='0 0 24 24' xmlns='http://www.w3.org/2000/svg'><path d='M3 12h4v2H3v-2zm11 0h4v2h-4v-2zm-8-6h4v2H6V6zm0 8h4v2H6v-2zm8-8h4v2h-4V6zm0 8h4v2h-4v-2zm8-8h4v2h-4V6zm-8 8h4v2h-4v-2zm8 0h4v2h-4v-2zm-8 4h4v2H6v-2zm0 8h4v2H6v-2zm8-8h4v2h-4v-2zm0 4h4v2h-4v-2zm8-4h4v2h-4v-2zm0 8h4v2h-4v-2z' fill='%23EBF8FF' fill-opacity='0.3'/></svg>");
                border: 2px solid #E2E8F0;
                border-radius: 16px;
                padding: 20px;
                color: #2D3748;
                selection-background-color: #63B3ED;
                transition: all 0.3s ease;
            }
            QTextEdit:focus {
                border-color: #63B3ED;
                box-shadow: 0 0 0 4px rgba(99,179,237,0.15);
            }
            /* 优化滚动条样式 */
            QScrollBar:vertical {
                width: 8px;
                background: rgba(227, 242, 253, 0.3);
                border-radius: 4px;
                margin: 4px 0;
            }
            QScrollBar::handle:vertical {
                background: #CBD5E0;
                border-radius: 4px;
                min-height: 40px;
            }
            QScrollBar::handle:vertical:hover {
                background: #A0AEC0;
            }
        """)

        # 输入区域（统一设计语言）
        self.text_2 = QtWidgets.QTextEdit(Form)
        self.text_2.setGeometry(QtCore.QRect(20, 540, 640, 80))
        self.text_2.setStyleSheet("""
            QTextEdit {
                background: white;
                border: 2px solid #E2E8F0;
                border-radius: 12px;
                padding: 12px 20px;
                color: #4A5568;
                font: 11pt '微软雅黑';
                transition: border-color 0.3s ease;
            }
            QTextEdit:focus {
                border-color: #4299E1;
                box-shadow: 0 0 0 2px rgba(66,153,225,0.2);
            }
            QTextEdit::placeholder {
                color: #A0AEC0;
                font-style: italic;
            }
        """)

        # 发送按钮（专业版）
        self.but_1 = QtWidgets.QPushButton(Form)
        self.but_1.setGeometry(QtCore.QRect(680, 540, 120, 80))
        self.but_1.setStyleSheet("""
            QPushButton {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 #63B3ED,
                    stop:1 #4299E1
                );
                border-radius: 12px;
                color: white;
                font: bold 12px '微软雅黑';
                padding: 12px;
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            }
            QPushButton:hover {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 #4299E1,
                    stop:1 #3182CE
                );
                transform: translateY(-1px);
                box-shadow: 0 4px 12px rgba(66,153,225,0.3);
            }
            QPushButton:pressed {
                transform: translateY(1px);
                box-shadow: 0 2px 8px rgba(66,153,225,0.2);
            }
        """)

        # 语音按钮
        self.but_2 = QtWidgets.QPushButton(Form)
        self.but_2.setGeometry(QtCore.QRect(6800, 640, 120, 40))  # 修正坐标错误
        self.but_2.setStyleSheet("""
            QPushButton {
                background: #48BB78;
                border-radius: 8px;
                color: white;
                font: 10px '微软雅黑';
                padding: 8px 12px;
                transition: all 0.3s ease;
            }
            QPushButton:hover {
                background: #38A169;
                transform: translateY(-1px);
                box-shadow: 0 3px 8px rgba(72,187,120,0.3);
            }
            QPushButton:pressed {
                transform: translateY(1px);
                box-shadow: 0 1px 4px rgba(72,187,120,0.3);
            }
        """)

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "AI助手 1.0"))
        self.text_2.setPlaceholderText(_translate("Form", "输入消息..."))
        self.but_1.setText(_translate("Form", "发送"))
        self.but_2.setText(_translate("Form", "语音输入"))