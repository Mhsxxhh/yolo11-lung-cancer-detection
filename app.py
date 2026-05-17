import os
os.environ["KMP_DUPLICATE_LIB_OK"]="TRUE"
import sys
import PySide6
import torch
import cv2
from PySide6.QtWidgets import QMainWindow,QApplication,QFileDialog
from PySide6.QtGui import QPixmap,QImage
from PySide6.QtCore import QTimer
 
# from main_window_ui import Ui_CodingLearningCorner
from main_window_ui import Ui_MainWindow
from ultralytics import YOLO
from collections import defaultdict
import numpy as np

def covert2QImage(img):
    height,width,channel = img.shape
    return QImage(img,width,height,width * channel,QImage.Format_RGB888)#将一个 NumPy 数组（通常是一个由 OpenCV 或其他图像处理库产生的图像）转换为一个 QImage 对象，以便在 Qt 框架中使用。
class MainWindow(QMainWindow,Ui_MainWindow):
    def __init__(self):
        super(MainWindow,self).__init__()
        self.setupUi(self)
        self.model=YOLO('best.pt')
        #创建timer
        self.timer = QTimer()
        self.timer.setInterval(0.001)
        self.video = None
        self.bind_slots()
 
    def image_pred(self,frame):
        results = self.model(frame,conf=0.5)
        annnotation_img=results[0].orig_img
        for r in results[0]:
            r.names=['结节',"癌症","腺癌"]
            annnotation_img = r.plot(img=annnotation_img,conf=True)
        return annnotation_img#对输入的frame进行预测，并且试图在图像上绘制检测结果。
 
    def open_image(self):
        print("点击了检测图片")
        file_path = QFileDialog.getOpenFileName(self,dir="E:/项目/BaiduNetdiskDownload/yolov11源代码/ultralytics-8.3.2/datasrts/train/images",filter="*.jpg;*.png;*.jpeg;*.webp")
        if file_path[0]:
            file_path = file_path[0]
            frame=cv2.imread(file_path)
            adapt_img=self.crop_adapt(self.input,frame)
            self.input.setPixmap(QPixmap.fromImage(adapt_img))
            pre_img = self.image_pred(frame)
            adapt_pre_img=self.crop_adapt(self.output,pre_img)
            self.output.setPixmap(QPixmap.fromImage(adapt_pre_img))          
    def video_pred(self):
        
        ret,frame = self.video.read()
        if not ret:
            self.timer.stop()
        else:
            # frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
            adapt_img=self.crop_adapt(self.input,frame)
            self.input.setPixmap(QPixmap.fromImage(adapt_img))
            pre_img=self.image_pred(frame)
            adapt_pre_img=self.crop_adapt(self.output,pre_img)
            self.output.setPixmap(QPixmap.fromImage(adapt_pre_img))
       
  
    def open_video(self):
        print("点击了检测视频")
        file_path = QFileDialog.getOpenFileName(self,dir="E:/项目/BaiduNetdiskDownload/4500数据集/视频",filter="*.mp4;*avi")
        
        if file_path[0]:
            file_path = file_path[0]
            self.video = cv2.VideoCapture(file_path)
            self.timer.start()
    def crop_adapt(self, label, img_src):
        print('origin:{}'.format(img_src.shape))
        ih, iw, _ = img_src.shape
        w = label.geometry().width()
        h = label.geometry().height()
        # keep original aspect ratio
        if iw / w > ih / h:
            scal = w / iw
            nw = w
            nh = int(scal * ih)
            img_src_ = cv2.resize(img_src, (nw, nh))
            _img_src_=cv2.copyMakeBorder(img_src_,int((h-nh)/2),int((h-nh)/2),0,0,borderType=cv2.BORDER_CONSTANT,value=0)
        else:
            scal = h / ih
            nw = int(scal * iw)
            nh = h
            img_src_ = cv2.resize(img_src, (nw, nh))
            _img_src_=cv2.copyMakeBorder(img_src_,0,0,int((w-nw)/2),int((w-nw)/2),borderType=cv2.BORDER_CONSTANT,value=0)
        frame = cv2.cvtColor(_img_src_, cv2.COLOR_BGR2RGB)
        img = QImage(frame.data, frame.shape[1], frame.shape[0], frame.shape[2] * frame.shape[1],
                          QImage.Format_RGB888)
        return img
    def bind_slots(self):
        self.det_image.clicked.connect(self.open_image)
        self.det_video.clicked.connect(self.open_video)
        # 绑定timer
        self.timer.timeout.connect(self.video_pred)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    # app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()