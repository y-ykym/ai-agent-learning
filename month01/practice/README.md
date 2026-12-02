# 1か月目の練習コード

教材を追いながら書いたコードを、教材ごとに置く。
成果物（`../summarize.py`）とは分けて管理する。

| フォルダ | 教材 |
|---|---|
| [platform-101/](platform-101/) | Anthropic Academy「Claude Platform 101」 |
| [building-with-api/](building-with-api/) | Anthropic Academy「Building with the Claude API」 |
| [context-engineering/](context-engineering/) | 記事「Effective context engineering for AI agents」 |

## 動かし方
```bash
# リポジトリのルートで実行
docker compose run --rm month01 python practice/building-with-api/ファイル名.py
```

## 決まり
- 教材のコードを丸写しせず、自分で打って、自分の言葉でコメントを書く。
- 各フォルダの README には、ファイルごとの中身だけを書く。
- 試したこと・わかったことは学習メモ `notes/YYYY-MM-DD.md` に書く。
