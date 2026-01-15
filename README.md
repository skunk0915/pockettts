# 🎙️ Pocket TTS Voice Cloner

[kyutai-labs/pocket-tts](https://github.com/kyutai-labs/pocket-tts) ライブラリを使用した音声クローニングアプリケーションです。参照音声をアップロードして、その声でテキストを読み上げることができます。

このPJのGithHub：https://github.com/skunk0915/pockettts

## 機能

- **音声クローニング**: 参照音声から声の特徴を抽出し、任意のテキストを読み上げ
- **Web UI**: Gradio を使用した使いやすいブラウザインターフェース
- **CLI**: コマンドラインからの音声生成にも対応

## 必要要件

- Python 3.8+
- CUDA対応GPU（推奨）
- Hugging Face アカウント（gated モデルへのアクセスに必要）

## インストール

```bash
# リポジトリをクローン
git clone https://github.com/kyutai-labs/pocket-tts.git
cd pockettts

# 依存関係をインストール
pip install -r requirements.txt

# Hugging Face にログイン（初回のみ）
huggingface-cli login
```

## 使い方

### Web UI（推奨）

```bash
python app.py
```

ブラウザで `http://localhost:7860` を開いて使用します。

1. **参照音声**: クローンしたい声の録音データ（5秒〜30秒程度が推奨）をアップロード
2. **テキスト**: 喋らせたい内容を入力
3. **生成**: 「音声を生成する」ボタンを押す

### CLI

```bash
python pocket_tts_clone.py --ref reference.wav --text "こんにちは" --out output.wav
```

**オプション:**
- `--ref`: 参照音声ファイルのパス（必須）
- `--text`: 読み上げるテキスト（必須）
- `--out`: 出力ファイルパス（デフォルト: `output.wav`）

## 注意事項

- 最初の実行時はモデルのダウンロードが行われるため、時間がかかる場合があります
- 音声クローニング機能を使用するには、Hugging Face の gated モデルへのアクセス許可が必要です

## ライセンス

このプロジェクトは [pocket-tts](https://github.com/kyutai-labs/pocket-tts) ライブラリに依存しています。ライセンスについては元のリポジトリを参照してください。
