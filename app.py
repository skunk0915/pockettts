import gradio as gr
from pocket_tts import TTSModel
import scipy.io.wavfile
import tempfile
import os

# Global model variable to load once
model = None

def get_model():
    global model
    if model is None:
        print("Loading model...")
        try:
            # Try to ensure we are logged in (uses the cached token)
            from huggingface_hub import login, HfApi
            try:
                # This will use the cached token if available
                api = HfApi()
                user_info = api.whoami()
                print(f"Logged in to Hugging Face as: {user_info['name']}")
            except Exception:
                print("Not explicitly logged in to Hugging Face, relying on local cache.")
            
            model = TTSModel.load_model()
            
            if not model.has_voice_cloning:
                print("WARNING: Model loaded WITHOUT voice cloning support.")
                print("This usually means the gated weights could not be downloaded.")
            else:
                print("SUCCESS: Model loaded WITH voice cloning support.")
                
        except Exception as e:
            print(f"Error during model loading: {e}")
            raise e
    return model

def synthesize(reference_audio_path, text):
    if not reference_audio_path:
        return None, "Error: Reference audio is required."
    if not text:
        return None, "Error: Text is required."
    
    try:
        model = get_model()
        
        # Robust audio loading using librosa
        print(f"Reading reference audio (first 30s): {reference_audio_path}")
        import librosa
        import torch
        
        # Limit to 30 seconds to prevent hanging on long files and speed up processing
        # pocket-tts only needs a short sample for cloning.
        try:
            audio_np, sr = librosa.load(reference_audio_path, sr=model.sample_rate, mono=True, duration=30)
            print(f"Successfully loaded {len(audio_np)/model.sample_rate:.2f} seconds of audio.")
        except Exception as e:
            print(f"Librosa load failed: {e}")
            return None, f"音声ファイルの読み込みに失敗しました。WAV形式に変換して試してみてください。 Error: {str(e)}"

        audio_tensor = torch.from_numpy(audio_np).unsqueeze(0) # (1, samples)
        
        # Extract voice state
        print("Extracting voice features (this may take a few seconds)...")
        voice_state = model.get_state_for_audio_prompt(audio_tensor)
        
        # Generate audio
        print(f"Generating audio for: {text}")
        output_tensor = model.generate_audio(voice_state, text)
        
        # Save to temporary file
        temp_dir = tempfile.gettempdir()
        output_path = os.path.join(temp_dir, "pocket_tts_output.wav")
        scipy.io.wavfile.write(output_path, model.sample_rate, output_tensor.numpy())
        
        return output_path, "Successfully generated!"
    except Exception as e:
        return None, f"Error: {str(e)}"

# Define Gradio UI
with gr.Blocks(title="Pocket TTS Voice Cloner") as demo:
    gr.Markdown("# 🎙️ Pocket TTS Voice Cloner")
    gr.Markdown("元になる音声をアップロードして、オリジナルの音声でテキストを読み上げます。")
    
    with gr.Row():
        with gr.Column():
            ref_input = gr.Audio(label="参照音声 (Reference Audio)", type="filepath")
            text_input = gr.Textbox(label="読み上げるテキスト (Text to Synthesize)", placeholder="ここにテキストを入力してください...", lines=3)
            submit_btn = gr.Button("音声を生成する", variant="primary")
        
        with gr.Column():
            audio_output = gr.Audio(label="生成された音声 (Generated Audio)")
            status_output = gr.Textbox(label="ステータス", interactive=False)
            
    submit_btn.click(
        fn=synthesize,
        inputs=[ref_input, text_input],
        outputs=[audio_output, status_output]
    )
    
    gr.Markdown("""
    ### 使い方
    1. **参照音声**: クローンしたい声の録音データ（5秒〜30秒程度が推奨）をアップロードまたは録音します。
    2. **テキスト**: 喋らせたい内容を入力します。
    3. **生成**: 「音声を生成する」ボタンを押すと、しばらくして音声が作成されます。
    
    *注意: 最初の一回目の実行時はモデルのダウンロードが行われるため、時間がかかる場合があります。*
    """)

if __name__ == "__main__":
    # Load model at startup to verify status immediately
    try:
        get_model()
    except Exception:
        pass 
    demo.launch()
