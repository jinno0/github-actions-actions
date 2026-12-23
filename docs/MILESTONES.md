# Milestones — github-actions-actions 実行分解

計画基準: 2026-12-24 / `9176554211164d78963cfc8e41296106c9265742`。
正本は [ORDER.md](../ORDER.md)。実装と評価の根拠は記載されたリポジトリ内の情報源を参照する。
Work の状態はこの基準時点の記録であり、実行時に最新 main/PR/run から復元する。commit や PR の存在だけでは達成にしない。

## 計画とWorkの対応

| Plan ID | 計画ノード | Work IDs |
|---|---|---|
| `GHA-ACTIONS-STABLE-001` | [ORDER.md](../ORDER.md) — 検証入口の緑化と採用準備 | MS-001-W1, MS-002-W1 |

事業参照はない。リポジトリ目的から計画を選び、各 Work の `Plan Ref` は同じ Plan ID へ戻る。

## マイルストーン

### MS-001: 検証入口の緑化

Outcome: `pytest -q` が現行リビジョンで exit 0 となり、回帰を検出できる緑の入口が回復する。
Acceptance: `pytest -q` が exit 0（失敗 0 件、coverage 閾値 80% 充足）。失敗時は原因と未達範囲を Evidence に残す。
Evidence: 2026-12-24、基準 `9176554` で `pytest -q` = 4 failed, 496 passed, 2 skipped。失敗は `tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data` と `tests/test_generate_telemetry_report.py` の 3 件で、時刻・データ依存の不一致が疑われる。
Status: done

### MS-002: 採用状況の測定証拠

Outcome: `scripts/scan_adoption.py` と既存メトリクス生成を現行リビジョンで実行し、採用状況と Acceptance Rate の現状証拠が `metrics/` に残る。
Acceptance: 既存の生成スクリプトを現行リビジョンで実行し、出力と実行条件（commit・コマンド・exit 状態）を Evidence に記録する。失敗時は原因を同じ Work に残す。
Evidence: pending。`metrics/` には生成物があるが、現行リビジョンでの再生成結果は未確認。
Status: planned
Depends: MS-001（緑の検証入口）

## 作業カード

### Plan Ref
Plan ID: `GHA-ACTIONS-STABLE-001`
Work ID: `MS-002-W1`

### Work MS-001-W1
Status: done
Evidence: 69a23178 で `python -m pytest -q` が exit 0。500件合格、既存の2件スキップ、coverage 90.41%（下限80%）。#36 の相対日時を使う修正を取り込み、coverage.json を生成後に実行した検証は5項目合格。
Task: 現行リビジョンで失敗する 4 件のテスト（tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data、tests/test_generate_telemetry_report.py::TestFilterEventsByPeriod::test_filter_by_recent_days・test_filter_handles_invalid_timestamps・TestIntegration::test_full_workflow_with_sample_data）の原因を切り分け、テストまたはスクリプトへ原因に対応する最小修正を行う。
Acceptance: 対象 worktree で `pytest -q` を実行して exit 0（失敗 0 件、coverage 閾値充足）。既存の pass していたテストを壊さず、assertion 弱化や skip 追加で緑化しない。

### Work MS-002-W1
Status: ready
Task: `scripts/scan_adoption.py` とメトリクス生成パイプラインを現行リビジョンで実行し、出力が現状を反映するか確認する。差分があれば `metrics/` またはスクリプトの最小修正で証拠を更新する。
Acceptance: 実行コマンド・対象 commit・exit 状態を Evidence に記録し、生成された採用・受入メトリクス出力が現行リビジョン由来であることを確認する。
