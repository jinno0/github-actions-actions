# llm-wiki log — github-actions-actions

検証済みの現行状態の変化だけを記す（run ごとの日付履歴ではない）。

## 計画基盤の現行状態（2026-12-14 照合、基準 2c152c9、OI-20261214-287 / skill dot-milestone-loop / attempt 10）

- 計画正本: `ORDER.md`（Plan ID `PLAN-GHA-001`）、`EVAL.md`、`docs/GOAL.md`、`docs/MILESTONES.md`（MS-001〜003 + WP-01〜04）、`docs/DOT.md` を本指示の専用 branch で再適用。Plan ID・Work ID・受入条件は OI-20261211-160 の初版から不変（計画キーと対象範囲の差分なし、skill の再利用規則に従う）。attempt 10 の差分は基準 commit・run 参照・証拠ハッシュの鮮度更新のみ。
- ready gate 形式: `docs/GOAL.md` の `## Next Action` は一意な `Status: ready` Work `WP-01`（受入率データ収集経路の現状照合）を指し、`### Work <ID>` 直下は `Status:`/`Task:`/`Acceptance:` の3行。`Status: ready` は WP-01 のみ。validator（tas_autopilot `repo_intent._milestone_work`）で WP-01 が解決することを照合済み。
- 公開状態: attempt 3〜8 の PR（#10〜#15）は main へ未着地のまま open。公開 commit 上の計画正本は未提供のため、本 branch からの PR が readiness の唯一の経路。PR 上の CI 失敗（Lint の Ruff/yamllint/verify、review-auto-merge の pre-flight）は本差分と無関係な既存原因（tests/ 内の ruff 指摘、workflow YAML の empty-lines、`gh pr view --json draft` の field 名誤り）であり、契約上 merge 前ゲートではない。
- 検証済みの事実: `metrics/review_metrics.json` は fixture 標本（test-repo-1/2、2026-02）のみ、`metrics/acceptance_rate.json`（2026-12-13 生成、commit 2c152c9）は `action=unknown`・suggestions=0 で実レビュー未計測。MET-002 の判定材料なし。
- AGENTS.md の `hub/runtime.yml`・`hub/policy/policy.current.md`・`hub/templates/prompt_task.md` への参照は実在しないため、実在する ORDER/GOAL/MILESTONES/charter/EVAL/LOOP/DOT への参照へ修正済み。
- 未整備: `REPO_METADATA.json`・`AUTOMATION.md` は別 lane の整備対象であり今回は作らない。
