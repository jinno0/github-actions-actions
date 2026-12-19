# llm-wiki log — github-actions-actions

検証済みの現行状態の変化だけを記す（run ごとの日付履歴ではない）。

## 2026-12-12 — 計画基盤を再適用（OI-20261212-224, skill dot-milestone-loop, attempt 5）

- attempt 4（OI-20261212-168、commit 53b9dd9）の validator 形式修正済み surface を同一 base `e04d88c` で再利用: `ORDER.md`（Plan ID `PLAN-GHA-001`）、`EVAL.md`、`docs/GOAL.md`、`docs/MILESTONES.md`（MS-001〜003 + WP-01〜04）、`docs/DOT.md`。計画キー・Work ID・AC は不変。計画文書はまだ main へ未着地（PR 経路で公開中）のため、本指示の専用 branch から再適用する。

## 2026-12-12 — 計画基盤の機械可読形式を修正（OI-20261212-168, skill dot-milestone-loop, attempt 4）

- 前回適用（OI-20261211-160、commit cee2b8d）の内容を再利用: `ORDER.md`（Plan ID `PLAN-GHA-001`）、`EVAL.md`、`docs/GOAL.md`、`docs/MILESTONES.md`（MS-001〜003 + WP-01〜04）、`docs/DOT.md`。計画キー・Work ID・AC は不変。
- 修正: 前回は `### Work WP-01` を `#### WP-01` 作業カード内に埋め込み、WP-02〜04 カード全体がその節本体となり TAS ready gate の「直下3行（Status/Task/Acceptance）」形式を満たさなかった。`## Work` 節へ全 `### Work <ID>` を移し、各エントリを3行形式にした。
- GOAL の Next Action は MILESTONES の一意な `Status: ready` Work `WP-01`（受入率データ収集経路の現状照合）を指す。`Status: ready` は WP-01 のみ。
- 検証済みの事実: `metrics/review_metrics.json` は fixture 標本（test-repo-1/2、2026-02）のみ、`metrics/acceptance_rate.json`（2026-12-11 生成、commit e04d88c）は `action=unknown`・suggestions=0 で実レビュー未計測。MET-002 の判定材料なし。
- AGENTS.md の `hub/runtime.yml`・`hub/policy/policy.current.md`・`hub/templates/prompt_task.md` への参照は実在しないため、実在する ORDER/GOAL/MILESTONES/charter/EVAL/LOOP/DOT への参照へ修正した（前回と同内容）。
- 未整備: `REPO_METADATA.json`・`AUTOMATION.md` は別 lane の整備対象であり今回は作らない。
