# ORDER — github-actions-actions

長期計画: [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)（正本は [.concept/charter.yml](.concept/charter.yml)）。
現在の唯一の実行指示: [docs/GOAL.md](docs/GOAL.md) `## Next Action` が指す [docs/MILESTONES.md](docs/MILESTONES.md) の ready Work。

## Current order

1. (P0, done) MS-002 安定化: pytest スイートの緑化 — 2026-12-21 に全パスへ復帰。以後は維持。
2. (P0, ready) `verify-review-metrics-baseline` — メトリクス収集状態の再検証と diagnosis/baseline 文書の現状更新（MILESTONES.md の Work 本文を参照）。
3. (external) 実パイロットプロジェクトからのレビューデータ収集 — 実利用に依存し自律 run の範囲外。条件が揃ったら新しい Work として MILESTONES.md へ戻す。

## Constraints

- 1 run = 1 bounded work item（[LOOP.md](LOOP.md)）。pytest 失敗 → TODO/FIXME → docs/実装の不一致の順で先頭1件。
- deploy・リリース・対外送信は実行禁止。main への直接 push も禁止。
- 追加・修正する候補はこの順序を更新してから着手する。
