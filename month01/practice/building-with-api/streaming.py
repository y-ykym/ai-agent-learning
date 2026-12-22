import os

import anthropic

client = anthropic.Anthropic()


def add_user_message(messages, text):
    messages.append({"role": "user", "content": text})


messages = []
add_user_message(messages, "Write a 1 sentence description of a fake database")

with client.messages.stream(
    model=os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5"),
    max_tokens=1000,
    messages=messages,
) as stream:
    # flush=True: ためずにすぐ画面へ出す（付けないと、まとめて表示されることがある）。
    for text in stream.text_stream:
        print(text, end="", flush=True)

    # 届いたかけらを SDK が組み立てた、完全な返答を受け取る。
    # 実際のアプリでは、これをデータベースなどに保存する。
    final_message = stream.get_final_message()

print("\n\n--- 完全な返答 ---")
print(final_message.model_dump_json(indent=2))
