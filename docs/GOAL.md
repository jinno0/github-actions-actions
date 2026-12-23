# GOAL.md — github-actions-actions

## Active Goal

PLAN-MS-002（MS-002 Stabilization & Adoption）: 時刻依存テストの失敗を解消し、導入判断に使える緑のスイートと品質証拠を維持する。

## Next Action

Milestone Work: [w-fix-stale-test-dates](MILESTONES.md#w-fix-stale-test-dates)

## 根拠

- 2026-12-23 観測: `pytest -q` で 4 failed / 496 passed。失敗は tests/test_generate_telemetry_report.py（3件）と tests/test_calculate_acceptance_rate.py（1件）で、fixture の固定日付 2026-02-04 等が陳腐化した時刻依存 assertion が原因。
- 長期方針: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。実行波と受入条件: [MILESTONES.md](MILESTONES.md)。ワーカー指示: [DOT.md](DOT.md)。
