print("Importing pocket_tts...")
from pocket_tts import TTSModel
print("Loaded model class")
print("Attempting to load model weights (this might download)...")
model = TTSModel.load_model()
print("Model loaded successfully!")
