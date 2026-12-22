import os

import anthropic

client = anthropic.Anthropic()
model = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")

# ステップ1: Agent を作る
# agent = client.beta.agents.create(
#     name="Line Counter",
#     model=model,
#     system="あなたは作業用のアシスタントです。作業内容を短く報告してください。",
#     tools=[
#         {
#             "type": "agent_toolset_20260401",
#             "default_config": {"enabled": True},
#             "configs": [
#                 {"name": "web_fetch", "enabled": False},
#                 {"name": "web_search", "enabled": False},
#             ],
#         }
#     ],
# )
# print(f"[Agent] id={agent.id} version={agent.version}")

# ステップ2: Environment を作る
# environment = client.beta.environments.create(
#     name="line-counter-env",
#     config={
#         "type": "cloud",
#         "networking": {"type": "limited", "allowed_hosts": []},
#     },
# )
# print(f"[Environment] id={environment.id}")

# ステップ3: Session を作る
session = client.beta.sessions.create(
    agent=os.environ["AGENT_ID"],
    environment_id=os.environ["ENVIRONMENT_ID"],
    title="line-counter",
)
print(f"[Session] id={session.id}")

# ステップ4: ストリームを開いてから依頼を送る
with client.beta.sessions.events.stream(session_id=session.id) as stream:
    client.beta.sessions.events.send(
        session_id=session.id,
        events=[
            {
                "type": "user.message",
                "content": [
                    {
                        "type": "text",
                        "text": "/tmp に3行のテキストファイルを作り、行数を数えて報告してください。",
                    }
                ],
            }
        ],
    )

    # ステップ5: イベントを読む
    for event in stream:
        if event.type == "agent.message":
            for block in event.content:
                if block.type == "text":
                    print(block.text)
        elif event.type == "agent.tool_use":
            print(f"[ツール] {event.name}")
        elif event.type == "session.status_idle":
            print(f"[停止] {event.stop_reason.type}")
            break
