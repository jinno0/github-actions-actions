# MILESTONES — github-actions-actions

長期計画の実行分解。目的の正本は [PURPOSE.md](../PURPOSE.md)。
Work の状態と証拠はこのファイルで管理する。

## Phase 3: Stabilization & Adoption（進行中）

- ✅ 各Actionの検証用ワークフロー (`examples/`)
- ✅ 各Actionの導入ガイド (`instructions/`)
- ✅ ドキュメント（README）の整備
- ⬜ 組織内プロジェクトへの導入とフィードバック収集

### Work TELEMETRY-PERIOD-TESTS
Status: ready
Task: `scripts/generate_telemetry_report.py` の期間フィルタテスト（`tests/test_generate_telemetry_report.py` の `test_filter_by_recent_days` / `test_filter_handles_invalid_timestamps` / `test_full_workflow_with_sample_data` ほか4失敗）が `2026-02-04` を「今日」とハードコードして日付経過で落ちるのを、現在日時から相対計算する固定値注入（freeze）で日付非依存に修正する。
Acceptance: `env -u PYTHONPATH python3 -m pytest -q -o addopts="" tests/test_generate_telemetry_report.py` が全件 PASS し、スイート全体（496 passed / 2 skipped 基準）で新規失敗ゼロー。実装の挙動（`filter_events_by_period` の絞り込み・無効タイムスタンプ保持）は変更しない。

## 証拠

- 2026-12-14 観測: `env -u PYTHONPATH python3 -m pytest -q -o addopts=""` → 4 failed, 496 passed, 2 skipped。失敗4件はすべて `tests/test_generate_telemetry_report.py` の日付依存。
