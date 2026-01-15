import os
import sys

try:
    print(f"Python: {sys.version}")
    print(f"CWD: {os.getcwd()}")
    import gradio
    print("Gradio version:", gradio.__version__)
    import torch
    print("Torch version:", torch.__version__)
    from pocket_tts import TTSModel
    print("Pocket TTS imported successfully")
except Exception as e:
    import traceback
    traceback.print_exc()
