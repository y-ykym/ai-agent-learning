# CLAUDE.md

このリポジトリで作業するときは、毎回この内容に従うこと。

## 目的
- エンジニアとしてAIエージェントに精通する。
- 6か月のロードマップに沿って学び、毎月1つ成果物を作る。
- 転職活動で学習の成果を見せるために公開している。

## 絶対に守ること
- **会社の業務データや社内情報は絶対に含めない。** コード・メモ・サンプル・コミットメッセージすべてが対象。
- 2か月目以降の「業務データ」は、すべて**架空のサンプル**で代用する。
- **APIキーは `.env` に書き、コミットしない。** イメージにも入れない（compose の `env_file` で渡す）。
- 公開リポジトリなので、個人の連絡先なども書かない。

## Claude がコードを書く範囲
- 成果物のコードは、本人が学びながら書く。
- Claude が書いてよいのは**ひな形まで**（ファイルの枠、関数名、TODO の目印、Dockerfile・compose などの環境）。
- 成果物の中身（API の呼び出し、処理の本体）は書かない。聞かれたら、ヒントや説明で手伝う。

## 進め方の方針
- 教材は無料のものを使う。有料講座は使わない。
- 教材は英語が多い。最新情報はWeb検索で確認する。
- 理論は仕組みがわかる程度でよい。深い数学は不要。
- API代を抑える。試作は Haiku（`claude-haiku-5-5`）、仕上げだけ Sonnet（`claude-sonnet-5-5`）。
  モデルは `.env` の `CLAUDE_MODEL` で切り替える。
- プログラムの言語は、その月の教材に合わせて選ぶ。
- README などの文書は日本語で書く。

## 費用の目安（API代、1ドル150円の概算）
- 1〜2か月目：月500〜1,500円
- 3か月目：月3,000〜8,000円
- 4〜6か月目：月5,000〜2万円
- Anthropic Console で月の上限額を設定しておく。

## ロードマップ

### 1か月目：AIを呼び出す
- 学ぶ：API、指示文、AIに見せる情報の整え方
- 教材：Anthropic Academy「Claude Platform 101」「Building with the Claude API」、記事「Effective context engineering for AI agents」
- 成果物：文書を要約する小さなプログラム

### 2か月目：道具を持たせる
- 学ぶ：MCP、スキル
- 教材：Anthropic Academy「Introduction to Model Context Protocol」「Introduction to agent skills」、Hugging Face「MCP Course」
- 成果物：自分の業務データを読めるMCPサーバー（データは架空）

### 3か月目：1体のエージェントを作る
- 学ぶ：エージェントの基本の型、ハーネス
- 教材：記事「Building effective agents」（型の部分のみ）、Hugging Face「Agents Course」、月末に書籍『仕組みからわかる大規模言語モデル』
- 成果物：業務を1つ最後までこなすエージェント

### 4か月目：複数体を協働させる
- 学ぶ：まとめ役＋作業役の分担、A2A
- 教材：Anthropic Academy「Introduction to subagents」、DeepLearning.AI「A2A: The Agent2Agent Protocol」、＠IT「マルチエージェント設計15のパターン」
- 成果物：調査・執筆・確認の3体チーム

### 5か月目：AI社員として運用する
- 学ぶ：AIのID、権限、責任者の人間
- 教材：Microsoft Learn「Entra Agent ID」（読むだけ）
- 成果物：4か月目のチームの権限表

### 6か月目：安全と品質
- 学ぶ：採点テストの作り方、攻撃の種類と守り方
- 教材：記事「Demystifying evals for AI agents」、OWASP「Top 10 for Agentic Applications」
- 成果物：3か月目のエージェントへの採点テスト20問

## リポジトリの決まり
- `monthXX/` に各月の README・コード・`Dockerfile` を置く。
- 教材を追いながら書く練習コードは `monthXX/practice/<教材名>/` に置き、成果物と分ける。
  教材ごとのフォルダに README は置かない。
- 新しい月を始めたら、ルートの `compose.yaml` にサービス `monthXX` を足す。
  `docker compose run --rm monthXX` で単体で動くようにする。
- 月が終わったら、ルート README の進み具合の表と「身につけたこと」を更新する。
- 学習メモは `notes/YYYY-MM-DD.md`（`notes/TEMPLATE.md` をコピー）。
  試したこと・わかったことは、練習コードの分もすべてここに書く。
