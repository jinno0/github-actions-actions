# llm-wiki log — github-actions-actions

検証済みの現行状態の変化だけを記す（run ごとの日付履歴ではない）。

## 計画基盤の現行状態（2026-12-14 照合、基準 2c152c9、OI-20261214-287 / skill dot-milestone-loop / attempt 10）

- 計画正本: `ORDER.md`（Plan ID `PLAN-GHA-001`）、`EVAL.md`、`docs/GOAL.md`、`docs/MILESTONES.md`（MS-001〜003 + WP-01〜04）、`docs/DOT.md` を本指示の専用 branch で再適用。Plan ID・Work ID・受入条件は OI-20261211-160 の初版から不変（計画キーと対象範囲の差分なし、skill の再利用規則に従う）。attempt 10 の差分は基準 commit・run 参照・証拠ハッシュの鮮度更新のみ。
- ready gate 形式: `docs/GOAL.md` の `## Next Action` は一意な `Status: ready` Work `WP-01`（受入率データ収集経路の現状照合）を指し、`### Work <ID>` 直下は `Status:`/`Task:`/`Acceptance:` の3行。`Status: ready` は WP-01 のみ。validator（tas_autopilot `repo_intent._milestone_work`）で WP-01 が解決することを照合済み。
- 公開状態: attempt 3〜8 の PR（#10〜#15）は main へ未着地のまま open。公開 commit 上の計画正本は未提供のため、本 branch からの PR が readiness の唯一の経路。PR 上の CI 失敗（Lint の Ruff/yamllint/verify、review-auto-merge の pre-flight）は本差分と無関係な既存原因（tests/ 内の ruff 指摘、workflow YAML の empty-lines、`gh pr view --json draft` の field 名誤り）であり、契約上 merge 前ゲートではない。
- 検証済みの事実: `metrics/review_metrics.json` は fixture 標本（test-repo-1/2、2026-02）のみ、`metrics/acceptance_rate.json`（2026-12-13 生成、commit 2c152c9）は `action=unknown`・suggestions=0 で実レビュー未計測。MET-002 の判定材料なし。
- AGENTS.md の `hub/runtime.yml`・`hub/policy/policy.current.md`・`hub/templates/prompt_task.md` への参照は実在しないため、実在する ORDER/GOAL/MILESTONES/charter/EVAL/LOOP/DOT への参照へ修正済み。
- 未整備: `REPO_METADATA.json`・`AUTOMATION.md` は別 lane の整備対象であり今回は作らない。

## 標準 rollout の現行状態（2026-12-14 照合、基準 2c152c9、OI-20261214-289 / skill repository-standard-rollout / attempt 3）

- commit guard: `tools/commit_guard.py`（固定 bundle の blob `10d29132`）と `COMMIT_GUARD.json`（baseline blob `5351ac00` の rule ID `registered-entrypoints`・`canonical-goal-and-milestones`）を導入。commit-msg hook は既存 managed hook を `.git/hooks/`（common dir）で上書き更新済み。外部 `core.hooksPath`（`~/.config/git/hooks`）は common hooks dir へ delegate するため発火経路は維持される。
- `REPO_ENVIRONMENT.json` を新設（repo-env-scan/v1: python + uv、`requires-python >=3.11`、evidence = `pyproject.toml`・`uv.lock`）。
- AGENTS.md: OI-20261214-287 の正本参照修正を継承した上で、共有仕組みへの接続節（tas-repository-standard `registry/standards.yaml`・`repository-standard-maintenance` skill・ローカル正本 ORDER/EVAL/LOOP/GOAL/MILESTONES/DOT）を追加。pinned snapshot の `tools/check_agents_wiring.py` で wired を確認（exit 0）。
- 計画正本（`ORDER.md`・`EVAL.md`・`docs/GOAL.md`・`docs/MILESTONES.md`・`docs/DOT.md`）は OI-20261214-287 の成果を内容変更なく再利用（Plan ID `PLAN-GHA-001`・Work `WP-01` ready・3行形式は不変）。
- relations memo: `tas-repository-standard` 関係を追加し、`ai-hub` 関係の evidence を本 run の prompt と再計算した sha256 で更新。
- 公開状態: 旧 skill branch の PR は main へ未着地のまま。本 branch（tas/auto/skill-OI-20261214-289）からの PR が readiness の公開経路。
