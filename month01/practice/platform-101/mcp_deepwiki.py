import os

import anthropic

# APIキーとモデル名は、compose の env_file が .env から渡してくれる。
client = anthropic.Anthropic()
model = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")

response = client.beta.messages.create(
    model=model,
    max_tokens=4096,
    # MCP connector はベータ版なので、この指定が必要。
    betas=["mcp-client-2025-11-20"],
    # ① 接続先（窓口）の宣言。DeepWiki の公開サーバーは認証不要。
    mcp_servers=[
        {
            "type": "url",
            "url": "https://mcp.deepwiki.com/mcp",
            "name": "deepwiki",
        }
    ],
    # ② 使ってよいツールの許可。いったん全部オフにして、1つだけオンに戻す。
    #    ツール名に「deepwiki_」は付けない（付けると無効のままになる）。
    tools=[
        {
            "type": "mcp_toolset",
            "mcp_server_name": "deepwiki",
            "default_config": {"enabled": False},
            "configs": {
                "read_wiki_structure": {"enabled": True},
            },
        }
    ],
    messages=[
        {
            "role": "user",
            "content": "anthropics/anthropic-sdk-python の解説ページの目次を教えて。",
        }
    ],
)

# 返事の中身を種類ごとに表示する。
for block in response.content:
    if block.type == "mcp_tool_use":
        print(f"[注文] {block.name} {block.input}")
    elif block.type == "mcp_tool_result":
        print("[結果] サーバーから届いた")
    elif block.type == "text":
        print(block.text)
