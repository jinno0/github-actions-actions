# MILESTONES — github-actions-actions

長期計画の実行分解。目的の正本は [PURPOSE.md](../PURPOSE.md)。
Work の状態と証拠はこのファイルで管理する。

## Phase 3: Stabilization & Adoption（進行中）

- ✅ 各Actionの検証用ワークフロー (`examples/`)
- ✅ 各Actionの導入ガイド (`instructions/`)
- ✅ ドキュメント（README）の整備
- ⬜ 組織内プロジェクトへの導入とフィードバック収集

### Work DATE-DEPENDENT-TESTS
Status: ready
Task: 固定日付の fixture timestamp がデフォルト期間フィルタ（直近7日）の範囲外となり失敗している4件（tests/test_generate_telemetry_report.py の TestFilterEventsByPeriod::test_filter_by_recent_days / test_filter_handles_invalid_timestamps / TestIntegration::test_full_workflow_with_sample_data、tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data）を、fixture を実行時刻からの相対時刻で生成する等の方法で日付非依存に修正する。対象スクリプト（scripts/generate_telemetry_report.py、scripts/calculate_acceptance_rate.py）の本番挙動は変更しない。
Acceptance: `pytest -q -o addopts=""` が failed 0 で終了する（496 passed / 2 skipped 基準から新規失敗・既存テスト削除ゼロ）。修正した4件が固定日付に依存しないことを fixture 生成ロジックから確認できる。

## 証拠

- 2026-12-15 観測: `pytest -q -o addopts=""` → 4 failed, 496 passed, 2 skipped。
  失敗4件はすべて fixture timestamp（2026-02-03 等の固定日付）が
  スクリプトのデフォルト期間フィルタ範囲外となる日付依存が原因。
