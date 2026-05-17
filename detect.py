# -*- coding: utf-8 -*-
"""
@Auth ： 挂科边缘
@File ：detect.py
@IDE ：PyCharm
@Motto:学习新思想，争做新青年
@Email ：179958974@qq.com
"""

from ultralytics import YOLO

if __name__ == '__main__':

    # Load a model
    model = YOLO(model=r'E:\BaiduNetdiskDownload\yolov11源代码\ultralytics-8.3.2\runs\train\exp2\weights\best.pt')
    model.predict(source='dataset/val/images',
                  save=True,
                  show=False,
                  )