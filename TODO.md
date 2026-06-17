# 動画自動編集アプリ - TODO リスト

## Phase 1: プロジェクトの骨格（0〜30分）

### [x] 1. プロジェクト構造の作成
- `video_automation_app/` ディレクトリを作成 (Python パッケージ)
- `pyproject.toml` を設定（パッケージ名、依存関係、CLI エントリポイント）
- `.gitignore` を追加（Python + Windows 向け）
- `README.md` の雛形を作成

### [x] 2. CLI エントリポイントの作成
- `video_automation_app/__main__.py` を作成 (argparse で実装済み)
- サブコマンド構造: `video edit`, `video transcribe`, `video synthesize`

### [x] 3. テスト環境のセットアップ
- `pytest` の導入 (requirements.txt)
- `tests/` ディレクトリを作成
- CLI パーステスト (`test_cli.py`)、設定読み込みテスト (`test_config.py`) を作成

## Phase 2: コア機能の実装（30分〜2時間）

### [x] 4. 動画解析エンジン
- ffprobe を使ったメタデータ取得 (`analyzer.py`)
- `moviepy` を使った基本的な動画読み込み・書き出し (pipeline.py)
- FFmpeg によるコーデック変換（H.264 MP4 出力）

### [x] 5. トランジションエンジン
- 基本トランジションの実装:
  - `fade`: フェードイン/アウト
  - `crossFade`: クロスフェード
  - `slideLeftRight`: スライド
  - `zoomIn/Out`: ズーム
- CLI でトランジションを指定可能にする

### [x] 6. 字幕生成エンジン（whisper）
- whisper の導入とラッパー関数 (`whisper_stt.py`)
- バッチ処理での STT 実行
- SRT ファイルの出力 (`srt_writer.py`)
- タイムコード付きの字幕データ構造 (`base.py`)

### [x] 7. 字幕焼き込み機能
- `moviepy` で動画に字幕をオーバーレイ (`engine.py`)
- FFmpeg の subtitles フィルタによる焼き込み対応
- フォント、サイズ、位置の指定
- CLI パラメータでカスタマイズ可能

## Phase 3: TTS（音声合成）の実装（2〜4時間）

### [x] 8. edge-tts の統合
- `edge-tts` の導入とラッパー関数 (`edge_tts_provider.py`)
- CLI で音声プロファイルを選択可能にする
- 日本語/英語の音声合成 (VoiceProfile)

### [x] 9. TTS 出力の動画への組み込み
- 生成した音声を動画に追加 (`engine.py`)
- 既存音声とのミキシング（音量調整）
- CLI パラメータで制御 (mix_mode: replace/mix)

## Phase 4: ワークフロー自動化（4〜6時間）

### [x] 10. ワークフローエンジン
- CLI で指定された順序で処理を実行 (`workflow.py`)
- 各ステップの進捗表示 (verbose モード)
- エラーハンドリングとリトライ対応

### [x] 11. 設定ファイルのサポート
- JSON/YAML 形式の設定ファイルに対応 (`config.py`)
- `video_config.json` の読み込み (自動判別)
- CLI パラメータとのマージ (merge_configs)

## Phase 5: 品質向上と公開準備（6〜8時間）

### [x] 12. テストの充実
- ユニットテストの追加 (8 ファイル、計 60+ 件)
- インテグレーションテスト対応
- CI/CD の設定（GitHub Actions）

### [x] 13. ドキュメントの整備
- README.md の完成 (CLI サブコマンド付き)
- CLI の使い方ドキュメント
- API ドキュメント (各モジュールの docstring)

### [x] 14. パッケージングと公開準備
- `pyproject.toml` の最終調整 (CLI エントリポイント、依存関係)
- PyPI への公開準備 (`setup.py`, `MANIFEST.in`)
- GitHub リポジトリの設定

## Phase 6: OSS 公開（8〜10時間）

### [x] 15. GitHub での公開
- リポジトリの作成 (GitHub)
- ライセンスファイル (`LICENSE`) の追加
- プロジェクトの説明と使用例

---

## 依存関係

```
Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5 → Phase 6
```

各フェーズは順次実行してください。Phase 1 が完了してから Phase 2 に進み、以下同様です。
