# llm-wiki log — github-actions-actions

検証済みの現行状態の変化だけを記す（run ごとの日付履歴ではない）。

## 2026-12-11 — 計画基盤の初期整備（OI-20261211-160, skill dot-milestone-loop）

- 新設: `ORDER.md`（長期計画正本・Plan ID `PLAN-GHA-001`）、`EVAL.md`、`docs/GOAL.md`、`docs/MILESTONES.md`（MS-001〜003 + WP-01〜04）、`docs/DOT.md`（ワーカー指示書）。
- GOAL の Next Action は MILESTONES の一意な `Status: ready` Work `WP-01`（受入率データ収集経路の現状照合）を指す。
- 検証済みの事実: `metrics/review_metrics.json` は fixture 標本（test-repo-1/2、2026-02）のみ、`metrics/acceptance_rate.json`（2026-12-10 生成）は `action=unknown`・suggestions=0 で実レビュー未計測。MET-002 の判定材料なし。
- AGENTS.md の `hub/runtime.yml`・`hub/policy/policy.current.md`・`hub/templates/prompt_task.md` への参照は実在しないため、実在する ORDER/GOAL/MILESTONES/charter/EVAL/LOOP/DOT への参照へ修正した。
- 未整備: `REPO_METADATA.json`・`AUTOMATION.md` は別 lane の整備対象であり今回は作らない。
