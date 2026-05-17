# -*- coding: utf-8 -*-
import os, sys,time
import ollama
import pyttsx3
# 音频处理模块导入
import wave
import pyaudio
import numpy as np
from faster_whisper import WhisperModel
# 导入UI文件
from UIProgram.uimain import *
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtCore import Qt, QTimer
# 接口模块导入
import requests

class MainWindow(QMainWindow):
    def __init__(self):
        # UI初始化
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        # self.ui.text_1.setEnabled(False)
        # get_audio参数初始化
        self.channels = 1
        self.chunk = 1024
        self.sample_rate = 44100
        self.time_count = 5
        self.audio_data = []
        # data_processing参数初始化
        self.model_size = "E:/项目/BaiduNetdiskDownload/yolov11源代码/ultralytics-8.3.2/ai/model/small"
        # 初始化模型
        self.model = WhisperModel(model_size_or_path=self.model_size,
                             device="cuda",
                             compute_type="float16",
                             local_files_only=True)
        # 触发关联
        self.click_sign()

    def click_sign(self):
        self.ui.but_1.clicked.connect(self.get_text)
        self.ui.but_2.clicked.connect(self.get_audio)

    # 获取输入的文本信息并发送
    def get_text(self):
        # 获取prompt框文本
        self.ui.but_2.setText("音频输入")
        text = self.ui.text_2.toPlainText()
        self.get_api_info(text)

    # 获取音频信息
    def get_audio(self):
        # 初始化音频暂存信息
        self.audio_data = []
        audio = pyaudio.PyAudio()
        stream = audio.open(format=pyaudio.paInt16,
                            channels=self.channels,
                            rate=self.sample_rate,
                            input=True,
                            frames_per_buffer=self.chunk)
        # 计时录制
        count = self.time_count
        for i in range(0, int(self.sample_rate/ self.chunk * count)):
            if (int((i+1)) % 43 == 0):
                self.ui.but_2.setText(f"正在录制：{int((i+1)/43)}s")
            data = stream.read(self.chunk)
            self.audio_data.append(data)
            self.ui.but_2.setEnabled(False)
            # 刷新操作（防止卡顿）
            QtWidgets.QApplication.processEvents()

        self.ui.but_2.setEnabled(True)
        self.ui.but_2.setText(f"处理中")

        #  终止流读取
        stream.stop_stream()
        stream.close()
        audio.terminate()

        # 生成音频缓存
        with wave.open("output.wav", 'wb') as wf:
            wf.setnchannels(self.channels)
            wf.setsampwidth(audio.get_sample_size(pyaudio.paInt16))
            wf.setframerate(self.sample_rate)
            wf.writeframes(b''.join(self.audio_data))
            wf.close()
        self.data_processing()
        self.ui.but_2.setText(f"语音输入")

    # 音频信息处理
    def data_processing(self):
        self.ui.but_2.setText("处理中")
        segments, info = self.model.transcribe(audio="output.wav",
                                              beam_size=5,
                                              language="zh", vad_filter=True,
                                              vad_parameters=dict(min_silence_duration_ms=1000))
        sum_text = ""
        for segment in segments:
            QtWidgets.QApplication.processEvents()
            sum_text += segment.text + ","
        print(sum_text.replace(" ", ""))
        self.ui.text_2.setText(sum_text)

    # 发送请求,采用流传输
    def get_api_info(self, text: str):
        str_text = ""
        stream = ollama.generate(
            stream=True,
            model='llama3.1:latest',
            prompt=text,
        )
        for chunk in stream:
            if not chunk['done']:
                text = chunk['response']
                str_text += text
        # text = "  "+stream["response"]
            self.ui.text_1.setText("  "+str_text)
            QtWidgets.QApplication.processEvents()
        self.read_text_files(str_text)

    # 朗读
    def read_text_files(self,te):
        # 初始化tts引擎
        engine = pyttsx3.init()
        # 设置发音速度
        rate = engine.getProperty('rate')
        engine.setProperty('rate', rate - 50)
        # 发声
        text = f"{te}"
        engine.say(text)
        engine.runAndWait()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    win = MainWindow()
    window = MainWindow()
    win.show()
    sys.exit(app.exec_())


