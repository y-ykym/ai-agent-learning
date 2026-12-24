claudeに構造化データを出させたい時。
json, csv, コードなどなど..。

## 従来のやり方

role: assistantのメッセージとしてコードブロックの始まりの部分（"```csv"など）を書く
→ Claudeはその返事を "```" で括って回答しようとする
→ それを利用して、ストップシーケンスで"```"を指定するとデータ本体だけ生成したタイミングで、claudeは生成をやめ、構造化データ部分のみを返答する

```python
from anthropic import Anthropic

client = Anthropic()

response = client.messages.create(          # 4. 送信する
    model="claude-haiku-4-5",
    max_tokens=1024,
    messages=[
        {"role": "user",
         "content": "架空の文房具3つを、商品名と価格のCSVで作って"},  # 1. 依頼
        {"role": "assistant", "content": "```csv"},             # 2. 書き出し
    ],
    stop_sequences=["```"],                 # 3. 終わりの印
)

text = response.content[0].text.strip()     # 5. 整える
print(text)
```

## 新しいやり方

pydanticをoutput_formatに渡す

```python
from anthropic import Anthropic
from pydantic import BaseModel

class Contact(BaseModel):   # ほしい形を決める
    name: str
    email: str

client = Anthropic()
response = client.messages.parse(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[{"role": "user",
               "content": "名前とメールを抜き出して：山田太郎 taro@example.com"}],
    output_format=Contact,  # 形を渡す
)

if response.stop_reason == "end_turn":   # 最後まで書けたか確認
    print(response.parsed_output.name)   # 山田太郎
```