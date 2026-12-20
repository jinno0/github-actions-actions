# MILESTONES — github-actions-actions

長期計画の正本: [.concept/charter.yml](../.concept/charter.yml)。目的は [PURPOSE.md](../PURPOSE.md)。
本書は現在の実行状態を持つ milestone 台帳であり、詳細計画の重複管理はしない。

## MS-001: MVP: 13種のAI Actionsを提供・検証完了

Status: achieved
根拠: charter.yml MS-001（status: done）。13種の AI Actions・instructions/・examples/ が揃い、pytest suite は回帰対象として維持されている。

## MS-002: Stabilization & Adoption

Status: active
根拠: charter.yml MS-002（status: active、priority P0）。パイロット導入・受入率ベースライン（metrics/acceptance-rate-baseline-2026-02-07.md はデータ未収集）が残る。品質ゲートは Work fix-failing-pytest-test の受入で緑化済み。
次の作業: リポジトリ内で実行可能な作業はエージェント入口文書と実装の不一致の解消（下記 Ready Work）。受入率データの収集は実利用を伴う外部依存であり、自律 run の範囲外。

## MS-003: Organization-wide Rollout

Status: planned
根拠: charter.yml MS-003（status: planned、priority P1）。採用リポジトリ数>=5・受入率>=75% が受入条件。MS-002 の受入後に開始する。

## Ready Work

### Work align-agents-required-files
Status: ready
Task: AGENTS.md の「必読ファイル」節とタスク実行ワークフローが、存在しない hub/runtime.yml・hub/policy/policy.current.md・hub/templates/prompt_task.md を必読・必須として挙げている不一致を修正し、実在する正本（PURPOSE.md・SYSTEM_CONSTITUTION.md・LOOP.md・TESTING.md）への参照に揃える。
Acceptance: AGENTS.md が必読・参照として挙げるリポジトリ内パスが全て実在し、`grep -n "hub/" AGENTS.md` で不存在パスへの参照が残らないこと。既存の構成説明や手順の意味は変えない。

## Completed Work

### Work fix-failing-pytest-test
Status: done
Task: `pytest` で失敗していた4件（tests/test_generate_telemetry_report.py::TestFilterEventsByPeriod::test_filter_by_recent_days・test_filter_handles_invalid_timestamps・TestIntegration::test_full_workflow_with_sample_data と tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data）について、固定日付 fixture が現在日付基準の時間フィルタ窓を経年で外れた原因を特定し、動的 timestamp への置換で解消した。
Acceptance: `pytest` 全体が exit 0（500 passed / 2 skipped）で、既存の PASSED テストを後退させない。

### Evidence: fix-failing-pytest-test
- 原因: 4件の失敗は fixture の固定日付（2026-02 初旬）が `datetime.now(UTC)` 基準の時間フィルタ（直近7日等）を経年で外れたことが原因。対象テストの timestamp を `datetime.now(UTC)`/`timedelta` ベースへ置換した。
- 検証: 2026-12-20、この commit 上で `pytest -q` が 500 passed / 2 skipped / exit 0（修正前は commit 01227b1 で 4 failed / 496 passed / 2 skipped を観測）。
