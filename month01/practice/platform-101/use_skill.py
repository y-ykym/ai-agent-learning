import os

import anthropic

# APIキー・モデル名・SKILL_ID は、compose の env_file が .env から渡してくれる。
client = anthropic.Anthropic()
model = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")
skill_id = os.environ["SKILL_ID"]

# 架空のアクティビティログ（サンプル）。
activity_log = """\
09:10 ログイン画面の文言を修正した
10:30 検索機能のテストを3件追加した
13:00 レビューで指摘された命名を直した
15:45 デプロイ手順書の更新を始めたが、権限がなく止まっている
"""

response = client.messages.create(
    model=model,
    max_tokens=4096,
    # Skill は container の skills 配列で渡す。複数も指定できる。
    container={
        "skills": [
            {"type": "custom", "skill_id": skill_id, "version": "latest"},
        ]
    },
    # Skill はコード実行の環境で動くので、このツールが必須。
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
    messages=[
        {
            "role": "user",
            "content": f"次のアクティビティログから、日次ステータスレポートを作って。\n\n{activity_log}",
        }
    ],
)

# 返事のテキスト部分だけを表示する。
for block in response.content:
    if block.type == "text":
        print(block.text)
