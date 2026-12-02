"""文書を要約する小さなプログラム（1か月目）。

これから自分で書く。下の TODO を順に埋めていく。

使い方:
    python summarize.py <テキストファイルのパス>
"""

import os
import sys

# 試作は Haiku、仕上げだけ Sonnet。.env の CLAUDE_MODEL で切り替える。
MODEL = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")


def summarize(text: str) -> str:
    # TODO: Claude API を呼び出して、text の要約を返す
    raise NotImplementedError("summarize() はまだ書いていません")


def main() -> None:
    # TODO: コマンドラインで渡されたファイルを読み込む
    # TODO: summarize() を呼び、結果を表示する
    print(f"ひな形です。summarize.py を書いてください。（モデル: {MODEL}）")


if __name__ == "__main__":
    main()
