# 学習メモ

日付ごとに1ファイル作る。

- ファイル名：`YYYY-MM-DD.md`（例：`2026-12-02.md`）
- テンプレート：[TEMPLATE.md](TEMPLATE.md) をコピーして使う

```bash
cp notes/TEMPLATE.md notes/$(date +%F).md
```

> 会社の業務データや社内情報は書かないこと。
