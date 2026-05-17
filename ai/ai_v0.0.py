import pyaudio
import numpy as np
from faster_whisper import WhisperModel
import requests
import ollama

class audio_change_text():
    def __init__(self,p):
        self.channels = 1
        self.sample_rate = 44100
        self.chunk = 1024
        self.process = p
        # self.model_size = "C:\\001\\test\\fast-a\\faster-whisper-master\\model\\large-v3"
        # # 初始化模型
        # self.model = WhisperModel(model_size_or_path=self.model_size,
        #                      device="cuda",
        #                      compute_type="float16",
        #                      local_files_only=True)

    # 获取音频信息
    def get_audio(self):
        print("开始处理")
        stream = p.open(format=pyaudio.paInt16,
                        channels=self.channels,
                        rate=self.sample_rate,
                        input=True,
                        frames_per_buffer=self.chunk)

        while True:
            data = stream.read(self.chunk)
            audio_data = np.frombuffer(data, dtype=np.int16)
            # self.data_processing(audio_data)

    # 音频信息处理
    def data_processing(self,audio_data):
        segments, info = self.model.transcribe(audio=audio_data,
                                          beam_size=5,
                                          language="zh", vad_filter=True,
                                          vad_parameters=dict(min_silence_duration_ms=1000))
        sum_text = ""
        for segment in segments:
            sum_text += segment.text + ","
        print(sum_text.replace(" ", ""))
        # # 输出
        # data_pro = ""
        # self.post_data(data_pro)



if __name__ == '__main__':
    p = pyaudio.PyAudio()
    audio = audio_change_text(p)
    audio.get_audio()


