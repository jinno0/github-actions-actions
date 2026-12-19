# MILESTONES — github-actions-actions

[大目標](../PURPOSE.md) と [LOOP.md](../LOOP.md) の候補順位に従って実行単位を分ける。受入は各 Work の `Acceptance:` に従う。

## MS-G1: テストスイート緑化（Phase 3 安定化）

Outcome: 既定のテストコマンドが失敗なく終了する。
Acceptance: `pytest -q --no-cov` が exit 0。
Status: in_progress
根拠: 2026-12-18 の観測で `pytest -q --no-cov` は 4 failed / 496 passed / 2 skipped（tests/test_calculate_acceptance_rate.py と tests/test_generate_telemetry_report.py）。

### Work WP-G1-01

Status: ready
Task: tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data の失敗（実行時点で 'Acceptance Rate: 0.0%' が出力され '66.67%' を期待）を LOOP.md の規律に従い最小差分で修正する。サンプルデータと対象スクリプトのどちらが正かを確認し、assertion を弱めない。
Acceptance: `pytest -q --no-cov tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data` が exit 0 になり、`pytest -q --no-cov` 全体の failed 数が 4 未満になる。

## 残課題メモ

- 残り3件の失敗（tests/test_generate_telemetry_report.py の期間フィルタ・統合テスト）は WP-G1-01 受入後に同じ順位で次の Work へ分ける。
