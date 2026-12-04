import time

import anthropic

client = anthropic.Anthropic()

models = [
    "claude-haiku-5-5",
    "claude-sonnet-5-5",
    "claude-opus-5-5",
    # "claude-fable-5-2"
]

prompt = "犬とは何か、2文で説明して"

for model in models:
    start = time.perf_counter()
    response = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    elapsed = time.perf_counter() - start

    text = "".join(b.text for b in response.content if b.type == "text")

    print(f"=== {model}（{elapsed:.2f}秒）")
    print(response.usage)
    print(text)
    print()
