# プロジェクト概要：動画自動編集アプリ（Video Automation App）

## 目的
動画を自動的に解析・処理し、テキストベースの指示でトランジションや字幕、音声合成などを実行するPython CLIツール。動画制作のワークフローを自動化することで、手動での編集作業を大幅に削減する。

## 技術スタック
- **言語:** Python 3.x
- **動画処理:** moviepy（基本動画操作）, FFmpeg（高度なコーデック変換・フィルタリング）
- **音声合成 (TTS):** edge-tts / pyttsx3
- **字幕生成:** whisper（STT）、ass-timecode（SRT/ASS生成）
- **画像処理:** Pillow、OpenCV
- **データ保存:** JSONファイル (`video_config.json`)

## 核心ロジック・仕様

### 1. テキスト指示による動画構築
JSON/YAML形式の設定ファイルに記述した指示をパースし、順次動画を構築するパイプラインエンジン。
```json
{
  "clips": [
    {"type": "video", "path": "src/intro.mp4"},
    {"type": "text_overlay", "text": "Hello World!", "duration": 3},
    {"type": "audio_transition"}
  ]
}
```

### 2. トランジション・エフェクトエンジン
基本トランジション（fade, crossFade, slide）に加え、カスタムエフェットの合成が可能。各クリップの境界で自動的に適用される。

- `crossFade`: オープニング/エンディングに使用
- `slideLeftRight`: カットシーン間の方向性表現
- `zoomIn/Out`: 強調ポイントでの使用

### 3. 自動字幕生成＆同期エンジン
音声トラックからSTTによるテキスト抽出し、タイムコード付きのSRTファイルを自動生成。必要に応じて画面にオーバーレイ表示する機能も提供する。

### 4. 音声合成（TTS）連携
edge-tts を利用して高品質な日本語/英語音声を生成し、動画内に挿入可能。キャラクターごとのボイスプロファイル管理にも対応。

## 出力形式
- MP4 (H.264/H.265)
- MOV (QuickTime互換)
- WebM（Web用途向け）
