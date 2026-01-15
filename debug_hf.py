import traceback
from huggingface_hub import hf_hub_download
import os

try:
    print("Trying to download config.json from kyutai/pocket-tts...")
    path = hf_hub_download(repo_id='kyutai/pocket-tts', filename='config.json')
    print(f"Success! Downloaded to: {path}")
except Exception as e:
    print("Failed!")
    with open('error_debug.txt', 'w', encoding='utf-8') as f:
        f.write(traceback.format_exc())
    print("Error details saved to error_debug.txt")
