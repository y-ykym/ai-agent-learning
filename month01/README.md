# 1か月目：AIを呼び出す

**状態：** 🟡 進行中

## テーマ
API でAIを呼び出す基本を身につける。

## 学ぶこと
- Claude API の呼び出し方
- 指示文（プロンプト）の書き方
- AIに見せる情報の整え方（コンテキストエンジニアリング）

## 教材（無料）
- Anthropic Academy「Claude Platform 101」
- Anthropic Academy「Building with the Claude API」
- 記事「Effective context engineering for AI agents」（Anthropic）

## 成果物
**文書を要約する小さなプログラム**（Python）

- 入力：テキストファイル
- 出力：要約文
- サンプル文書は架空のもの（`samples/`）

## 動かし方
```bash
# リポジトリのルートで実行
cp .env.example .env   # 初回のみ。APIキーを書く
docker compose run --rm month01
docker compose run --rm month01 python summarize.py samples/sample.txt
```

## ファイル
| ファイル | 役割 |
|---|---|
| `summarize.py` | 要約プログラム本体（空のひな形。TODO を自分で埋める） |
| `Dockerfile` | 実行環境 |
| `requirements.txt` | 使うライブラリ |
| `samples/` | 架空のサンプル文書 |
| `practice/` | 教材を追いながら書いた練習コード |

## 学んだこと
<!-- 月末に3〜5行でまとめる -->
- 

## つまずいたこと・工夫したこと
<!-- 採用担当が読む前提で、具体的に書く -->
- 
