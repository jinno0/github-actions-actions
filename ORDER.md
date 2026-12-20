# ORDER — github-actions-actions 短期計画

- 進む到達点: [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md) 段階2「テスト基盤の安定化」（Plan ID: PLAN-GAA-STABILIZE-001）
- 直近の成果: 2026-12-20T15:11Z (UTC) 観測 — `python3 -m pytest -q -o addopts=""` で 4 failed / 463 passed / 2 skipped。加えて tests/scripts/test_generate_review_quality_dashboard.py が収集エラー（scripts/ のパッケージ化不足）。
- 順序: W-TS-001 → W-TS-002 → W-TS-003（3 Work は互いに独立。LOOP.md の「1 run = 1 改善」に従い1 run で1件ずつ処理する）
- 制約: SYSTEM_CONSTITUTION.md / LOOP.md（push・merge・対外送信は禁止。検証は `python3 -m pytest -q`）
- Work の受入条件: [docs/MILESTONES.md](docs/MILESTONES.md) の各 Work ID にリンクする。
- 次アクション（実行入口）: [docs/GOAL.md](docs/GOAL.md) `## Next Action`
- 事業参照: none — Task Packet に許可済み事業参照の提供なし。PURPOSE.md の既存目的から接続。

## 進捗

|Work ID|状態|備考|
|---|---|---|
|W-TS-001|ready|テレメトリ期間フィルタの2失敗を修正|
|W-TS-002|ready|acceptance rate CLI テストの1失敗を修正|
|W-TS-003|ready|review quality dashboard テストの収集エラーを解消|
