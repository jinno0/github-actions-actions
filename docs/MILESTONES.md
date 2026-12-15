# github-actions-actions — マイルストーン

長期の正本は [PURPOSE.md](../PURPOSE.md) と [.concept/charter.yml](../.concept/charter.yml)（MS-001 done / MS-002 active / MS-003 planned）。実行ポインタは [GOAL.md](GOAL.md) の `## Next Action`、ワーカー手順は [DOT.md](DOT.md)。

## MS-002: Stabilization & Adoption

Outcome: パイロット導入を通じて Actions の安定性を検証し、改善する。
Acceptance: 全Actionsが実環境で安定動作（エラー率<5%）、AIレビュー受入率>=70%・レビュー件数>=20（charter MS-002）。
Status: in_progress
Evidence: commit 93c5f55 で `pytest -q` は 4 failed / 496 passed / 2 skipped（2026-12-15 観測）。失敗は `test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data` と `test_generate_telemetry_report.py` の3件。

### Work GAA-001
Status: ready
Task: `pytest -q` で失敗する tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data を修正する。テストが用意するメトリクスJSON（outcome が approved/modified/rejected のオブジェクト配列）を scripts/calculate_acceptance_rate.py の CLI が 0 件と読み "Acceptance Rate: 0.0%" を出す原因を特定し、最小差分で修正する。
Acceptance: `pytest -q tests/test_calculate_acceptance_rate.py` が全件 PASS し、修正が他の既存テストを壊さないこと（`pytest -q` でこの件以外の新規失敗がない）。

## 残る既知の失敗

`tests/test_generate_telemetry_report.py` の3件（`TestFilterEventsByPeriod::test_filter_by_recent_days`、`TestFilterEventsByPeriod::test_filter_handles_invalid_timestamps`、`TestIntegration::test_full_workflow_with_sample_data`）も同じ観測で失敗。GAA-001 完了後の次 Work 候補。
