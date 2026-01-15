from pocket_tts import TTSModel
import scipy.io.wavfile
import argparse
import os

def clone_voice(reference_audio, text, output_file):
    print(f"Loading model...")
    model = TTSModel.load_model()
    
    print(f"Extracting voice state from {reference_audio}...")
    voice_state = model.get_state_for_audio_prompt(reference_audio)
    
    print(f"Generating audio for text: {text}")
    audio = model.generate_audio(voice_state, text)
    
    print(f"Saving output to {output_file}...")
    scipy.io.wavfile.write(output_file, model.sample_rate, audio.numpy())
    print("Done!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pocket TTS Voice Cloning CLI")
    parser.add_argument("--ref", type=str, required=True, help="Path to reference audio file")
    parser.add_argument("--text", type=str, required=True, help="Text to synthesize")
    parser.add_argument("--out", type=str, default="output.wav", help="Output WAV file path")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.ref):
        print(f"Error: Reference file {args.ref} not found.")
    else:
        clone_voice(args.ref, args.text, args.out)
