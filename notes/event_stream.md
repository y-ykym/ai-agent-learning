# レスポンスのストリーミング（Messages API）

Claude の返答を、完成を待たずに少しずつ受け取る方法です。
長い返答では、完成まで10〜30秒かかることがあります。ストリーミングなら、できた分から画面に出せます。

出典：[Anthropic Academy「レスポンスのストリーミング」](https://academy.claude.com/ja/courses/building-with-the-claude-api/response-streaming#understanding-stream-events)

Managed Agents のイベントストリームとは、イベントの種類が別です。そちらは [Managed_Agents.md](Managed_Agents.md) にまとめています。

## 6種類のイベント

1回のリクエストに対して、イベントが順番に届きます。
生成された中身を運ぶのは `content_block_delta` です。

![ストリームイベントの順番](images/stream_events_sequence.svg)

| イベント（`event.type`） | 役割 |
| --- | --- |
| `message_start` | 返答の始まり。`content` はまだ空 |
| `content_block_start` | ブロック（中身のまとまり）の始まり。文章かツールの呼び出しかなどがわかる |
| `content_block_delta` | ブロックに足す中身のかけら。何度も届く |
| `content_block_stop` | ブロックの終わり |
| `message_delta` | 止まった理由（`stop_reason`）と出力トークン数 |
| `message_stop` | 返答の終わり |

## 実際に届くデータ

「こんにちは」と返す場合の例です。主な項目だけを載せ、値は架空です。

```python
{"type": "message_start",
 "message": {"role": "assistant", "content": [], "usage": {"input_tokens": 12}}}

{"type": "content_block_start", "index": 0,
 "content_block": {"type": "text", "text": ""}}

{"type": "content_block_delta", "index": 0,
 "delta": {"type": "text_delta", "text": "こん"}}
{"type": "content_block_delta", "index": 0,
 "delta": {"type": "text_delta", "text": "にちは"}}

{"type": "content_block_stop", "index": 0}

{"type": "message_delta",
 "delta": {"stop_reason": "end_turn"}, "usage": {"output_tokens": 5}}

{"type": "message_stop"}
```

組み立てると、ストリーミングなしの返答と同じ形になります。

```python
{"role": "assistant",
 "content": [{"type": "text", "text": "こんにちは"}],
 "stop_reason": "end_turn",
 "usage": {"input_tokens": 12, "output_tokens": 5}}
```

- `index` は、`content` の何番目のブロックかを示す番号です。
- `content_block_delta` はブロックに足す中身、`message_delta` は返答全体に足す情報を運びます。

## ブロックが複数ある場合

ひとこと返してからツールを呼ぶと、文章が0番、ツールの呼び出しが1番のブロックになります。
`content_block_start` → `delta` → `stop` の部分だけを、ブロックの数だけ繰り返します。

```python
{"type": "message_start", ...}

# 0番目：文章
{"type": "content_block_start", "index": 0,
 "content_block": {"type": "text", "text": ""}}
{"type": "content_block_delta", "index": 0,
 "delta": {"type": "text_delta", "text": "天気を調べます"}}
{"type": "content_block_stop", "index": 0}

# 1番目：ツールの呼び出し
{"type": "content_block_start", "index": 1,
 "content_block": {"type": "tool_use", "id": "toolu_01", "name": "get_weather", "input": {}}}
{"type": "content_block_delta", "index": 1,
 "delta": {"type": "input_json_delta", "partial_json": "{\"city\": "}}
{"type": "content_block_delta", "index": 1,
 "delta": {"type": "input_json_delta", "partial_json": "\"東京\"}"}}
{"type": "content_block_stop", "index": 1}

{"type": "message_delta", "delta": {"stop_reason": "tool_use"}, ...}
{"type": "message_stop"}
```

- ツールの `delta` は JSON のかけらです。途中では読めないので、`content_block_stop` まで待ってつなげます。
- `stop_reason` の `tool_use` は、ツールの結果を待つために止まったという意味です。

## 受け取り方は2通り

### イベントを自分で選ぶ（`stream=True`）

```python
stream = client.messages.create(
    model=model, max_tokens=1000, messages=messages, stream=True
)
for event in stream:
    if event.type == "content_block_delta" and event.delta.type == "text_delta":
        print(event.delta.text, end="")
```

### 文字だけ受け取る（`messages.stream`）

```python
with client.messages.stream(
    model=model, max_tokens=1000, messages=messages
) as stream:
    for text in stream.text_stream:
        print(text, end="")

    final_message = stream.get_final_message()
```

- `text_stream` から出てくるのは、`text_delta` の `text` の文字列だけです。
- 届くイベントが減るわけではありません。SDK が全部受け取り、文字だけを選んで渡します。
- SDK は裏で返答を組み立てています。`get_final_message()` で、`stop_reason` や `usage` も含む完全な返答を取れます。
