# -*- coding: utf-8 -*-
from faster_whisper import WhisperModel

model_size = "C:\\001\\test\\fast-a\\faster-whisper-master\\model\\large-v3"
"""
    local_files_only=True 表示加载本地模型
    model_size_or_path=path 指定加载模型路径
    device="cuda" 指定使用cuda
    compute_type="int8_float16" 量化为8位
"""
model = WhisperModel(model_size_or_path=model_size, device="cuda", compute_type="float16",local_files_only=True)
print(f"模型 {model_size} ，加载完毕")

"""
    language="zh" 指定音频语言
    vad_filter=True 开启vad
    vad_parameters=dict(min_silence_duration_ms=1000) 设置vad参数
"""
segments, info = model.transcribe("C:\\001\\test\\fast-a\\faster-whisper-master\\1.wav",beam_size=5, language="zh", vad_filter=True, vad_parameters=dict(min_silence_duration_ms=1000))

print("Detected language '%s' with probability %f" % (info.language, info.language_probability))

sum = ""
for segment in segments:
    # print("[%.2fs -> %.2fs] %s" % (segment.start, segment.end, segment.text))
    sum += segment.text+","
print(sum.replace(" ",""))