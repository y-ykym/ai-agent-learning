import os

import anthropic

# APIキーとモデル名は、compose の env_file が .env から渡してくれる。
client = anthropic.Anthropic()

# tools配列はClaudeに利用可能なものを伝えます。
# 名前、説明、そして入力用のJSONスキーマです。
tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city to get weather for",
                }
            },
            "required": ["city"],
        },
    }
]

# run_toolは単なるハードコードされたルックアップです。
# 実際のアプリでは、データベースやAPIなどにアクセスすることになります。
def run_tool(name, tool_input):
    if name == "get_weather":
        return f"Weather in {tool_input['city']}: 95F, sunny"
    raise ValueError(f"Unknown tool: {name}")

messages = [
    {"role": "user", "content": "What should I wear in Austin today?"}
]

# エージェントループです。各イテレーションでClaudeにメッセージを送信し
# レスポンスのstop reasonで処理を分岐します。
while True:
    response = client.messages.create(
        model=os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5"),
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )

    print(f"Stop reason: {response.stop_reason}")

    if response.stop_reason == "end_turn":
        # Claudeの処理は完了です。最終的なテキストを出力してbreakします。
        for block in response.content:
            if block.type == "text":
                print(block.text)
        break

    elif response.stop_reason == "tool_use":
        # レスポンス内のツール使用ブロックを探し、それぞれを実行します。
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_tool(block.name, block.input)
                print(f"Tool call: {block.name} {block.input} -> {result}")
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }
                )

        # アシスタントのレスポンスとこちらのツール実行結果を
        # messagesに戻してから再度ループし、Claudeが回答できるようにします。
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})

    else:
        # max_tokensや拒否など、それ以外のstop reasonです。
        # messagesに変化がないため、ここで停止します。再度ループすると
        # 同じリクエストに何度も料金を払うことになります。
        print(f"Stopped early: {response.stop_reason}")
        break