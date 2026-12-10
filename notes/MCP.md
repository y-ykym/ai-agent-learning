# MCPとは
外部サービスの操作、データなどをclaudeから呼び出せるようにしたもの
サービスごとに実装せずに済むようにされた標準化された規格のこと

![img.png](images/mcp_server_three_primitives.svg)

# ツールと比べ何がいいの？
ツールで実装すると、外部サービスを呼び出す実装をこちらで持ち、外部サービスのAPI仕様変更などがあった場合にこちらで保守、サービスごとに対応しなければならない。

しかしMCPだと、それがサービス提供側に保守を委任できるのでこちらの保守コストがかからない

# Claude APIで外部サービスのMCPを使用するフロー
![img.png](images/mcp_connector_sequence_precise_terms.svg)

- tools/list：ツール定義の一覧を取得するMCPのメソッド
- tools/call：ツール名と引数を渡して、実行を依頼するMCPのメソッド
- mcp_tool_use：Claudeが「このツールをこの引数で使う」と出す内容
- mcp_tool_result：サーバーの実行結果をClaudeに渡す内容