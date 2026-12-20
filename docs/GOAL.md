# GOAL - github-actions-actions

## Active Goal

Phase 3（Stabilization & Adoption）を前進させる。品質計測スクリプトの信頼性を回復し、組織内導入（PURPOSE.md 成功条件）に耐える証拠を整える。

## Next Action

Milestone Work: [pytest-restore-green](MILESTONES.md#work-pytest-restore-green)

## 根拠

- PURPOSE.md「Phase 3: Stabilization & Adoption (In Progress)」と成功条件（組織内複数リポジトリでの採用、Acceptance Rate の継続向上）は、計測・品質スクリプトが正しく動くことが前提。
- 観測（2026-12-21, HEAD 01227b1）: `python3 -m pytest -q -o addopts=""` で 4 failed / 456 passed / 2 skipped。失敗は品質計測系スクリプト（calculate_acceptance_rate, generate_telemetry_report）に集中。加えて tests/scripts/test_generate_review_quality_dashboard.py が collection error（`scripts` パッケージ import 失敗）。
- 長期計画は [docs/GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)、短期優先順位は [ORDER.md](../ORDER.md) を参照。
