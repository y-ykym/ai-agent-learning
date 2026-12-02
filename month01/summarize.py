"""文書を要約する小さなプログラム（1か月目）。

いまは動作確認用のひな形。学習しながら改良していく。

使い方:
    python summarize.py <テキストファイルのパス>
"""

import os
import sys
from pathlib import Path

import anthropic

# 試作は Haiku、仕上げだけ Sonnet。.env の CLAUDE_MODEL で切り替える。
MODEL = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")

SYSTEM_PROMPT = "あなたは文書を要約するアシスタントです。要点を日本語で3行の箇条書きにまとめてください。"


def summarize(text: str) -> str:
    client = anthropic.Anthropic()  # ANTHROPIC_API_KEY を環境変数から読む
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"<document>\n{text}\n</document>"}],
    )
    if response.stop_reason == "refusal":
        return "（AIが回答を断りました）"
    return "".join(block.text for block in response.content if block.type == "text")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("使い方: python summarize.py <テキストファイルのパス>")
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    print(summarize(text))


if __name__ == "__main__":
    main()
