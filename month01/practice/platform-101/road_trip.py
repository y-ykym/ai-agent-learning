import os
import random

import anthropic

# APIキーとモデル名は、compose の env_file が .env から渡してくれる。
client = anthropic.Anthropic()

# 天気を調べる道具（ツール）を1つだけ持たせる。
weather_tool = {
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


# 本物の天気は調べず、毎回ランダムな天気を返すだけ。
def get_weather(city):
    condition = random.choice(["sunny", "cloudy", "rainy", "foggy"])
    temp_f = random.randint(50, 90)
    return f"Weather in {city}: {temp_f}F, {condition}"


messages = [
    {
        "role": "user",
        "content": "Plan a road trip out of San Francisco with two stops, "
                   "weighing weather and drive time.",
    }
]

# エージェントループ。ツールを使い終わるまで、送る→答えを見る、を繰り返す。
while True:
    response = client.messages.create(
        model=os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5"),
        max_tokens=16000,
        # adaptive: 考えるかどうか・どれだけ考えるかを Claude が決める。
        # summarized: 考えた中身の要約も返してもらう（付けないと空になる）。
        thinking={"type": "adaptive", "display": "summarized"},
        # effort は thinking の中ではなく output_config の中に書く。
        output_config={"effort": "high"},
        tools=[weather_tool],
        messages=messages,
    )

    # 返ってきたブロックを種類ごとに表示する。
    for block in response.content:
        if block.type == "thinking":
            print(f"[思考] {block.thinking}\n")
        elif block.type == "text":
            print(f"[回答] {block.text}\n")

    if response.stop_reason != "tool_use":
        # 終わり（end_turn）か、途中で止まった（max_tokens など）。
        if response.stop_reason != "end_turn":
            print(f"途中で止まりました: {response.stop_reason}")
        break

    # Claude が頼んだツールを実行して、結果をまとめる。
    tool_results = []
    for block in response.content:
        if block.type == "tool_use":
            result = get_weather(block.input["city"])
            print(f"[ツール] {block.input['city']} -> {result}\n")
            tool_results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": result,
                }
            )

    # 大事: 思考ブロックも含めて、返事をそのまま戻す。
    # 思考ブロックを抜くと、次の呼び出しでエラーになることがある。
    messages.append({"role": "assistant", "content": response.content})
    messages.append({"role": "user", "content": tool_results})
