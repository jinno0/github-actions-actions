# MILESTONES — github-actions-actions

長期計画の正本: [.concept/charter.yml](../.concept/charter.yml)。目的は [PURPOSE.md](../PURPOSE.md)。
本書は現在の実行状態を持つ milestone 台帳であり、詳細計画の重複管理はしない。

## MS-001: MVP: 13種のAI Actionsを提供・検証完了

Status: achieved
根拠: charter.yml MS-001（status: done）。13種の AI Actions・instructions/・examples/ が揃い、pytest suite は回帰対象として維持されている。

## MS-002: Stabilization & Adoption

Status: active
根拠: charter.yml MS-002（status: active、priority P0）。パイロット導入・受入率ベースライン（metrics/acceptance-rate-baseline-2026-02-07.md はデータ未収集）・品質ゲートの緑化が残る。
次の作業: リポジトリ内で実行可能な作業は pytest suite の失敗解消から始める（下記 Ready Work）。受入率データの収集は実利用を伴う外部依存であり、自律 run の範囲外。

## MS-003: Organization-wide Rollout

Status: planned
根拠: charter.yml MS-003（status: planned、priority P1）。採用リポジトリ数>=5・受入率>=75% が受入条件。MS-002 の受入後に開始する。

## Ready Work

### Work fix-failing-pytest-test
Status: ready
Task: `pytest` で失敗している4件（tests/test_generate_telemetry_report.py::TestFilterEventsByPeriod::test_filter_by_recent_days・test_filter_handles_invalid_timestamps・TestIntegration::test_full_workflow_with_sample_data と tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data）のうち先頭の1件について、実装またはテストの不整合の原因を特定し、最小修正で解消する。
Acceptance: 修正対象のテストが PASSED になり、`pytest` 全体の失敗件数が4件未満に減ること。既存の PASSED テストを後退させない。

### Evidence: fix-failing-pytest-test
- 観測: 2026-12-20、commit 01227b1 起点で `pytest --tb=no -q --no-cov` が 4 failed / 496 passed / 2 skipped。失敗は tests/test_generate_telemetry_report.py の3件と tests/test_calculate_acceptance_rate.py の1件（2026-12-19 commit 3a67b9a での観測と同一）。
