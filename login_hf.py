from huggingface_hub import login
import sys

if len(sys.argv) > 1:
    token = sys.argv[1]
    try:
        login(token=token)
        print("Successfully logged in to Hugging Face!")
    except Exception as e:
        print(f"Error: {e}")
else:
    print("Usage: python login_hf.py YOUR_HUGGINGFACE_TOKEN")
