# MILESTONES — github-actions-actions

計画基準は [短期計画](../ORDER.md) の固定コミット。判定は [評価](../EVAL.md)、
通常保守の順序と権限は [LOOP.md](../LOOP.md)、専任ワーカーの手順は
[DOT.md](DOT.md) を参照する。Action 実装・利用例・導入ガイドの整備は本リポが
担い、導入の採用判断は利用側リポジトリが担う。

## Plan ID と Work ID

| Plan ID | 計画ノード | Work IDs |
| --- | --- | --- |
| PLAN-TEST-GREEN | [P1 pytest -q が exit 0 のテストスイート](../ORDER.md#優先順と到達条件) | MS-001-fix-failing-tests |
| PLAN-ACTION-STRUCTURE | [P2 常に3点揃いの Action セット](../ORDER.md#優先順と到達条件) | none（欠落検出時に Work を起こす） |
| PLAN-ADOPTION-READINESS | [P3 導入判断に使える最新の文書面](../ORDER.md#優先順と到達条件) | none（不整合検出時に Work を起こす） |

`### Work <ID>` の本文は GOAL の `Next Action` が解決する 3 行（`Status` / `Task` /
`Acceptance`）に固定しているため、`Plan Ref` はこの表が正本。Work ID は同じ計画ノードの
次の実行で再利用し、別の Plan ID や全体計画を作り直さない。

## MS-001: テストスイートの緑化

Outcome: `pytest -q` がどの実行でも exit 0 で終わり、回帰を検出できる状態。

Acceptance: 対象コミットで `pytest -q` が exit 0（失敗 0 件）。コマンドと結果が
TAS run に残る。同一検証入力・条件の成功証拠は再利用できる。

Evidence: 2026-12-21 観測 — 投入 commit `a799a4615ba5605a41526a1c81b3e05bb4d3b950` で
`pytest -q` が 4 failed / 496 passed / 2 skipped。失敗は
`tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data` と
`tests/test_generate_telemetry_report.py` の 3 件
（`test_filter_by_recent_days`、`test_filter_handles_invalid_timestamps`、
`test_full_workflow_with_sample_data`）。telemetry 側は期間フィルタとサンプル
データの日付依存が疑われる。

### Work MS-001-fix-failing-tests
Status: ready
Task: `pytest -q` の失敗 4 件（`tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data` と `tests/test_generate_telemetry_report.py` の `test_filter_by_recent_days`・`test_filter_handles_invalid_timestamps`・`test_full_workflow_with_sample_data`）を修正する。まず失敗の根本原因（日付依存フィクスチャ等）を特定し、assert の弱化・skip 追加・テスト対象の削除では解消しない。
Acceptance: 対象コミットで `pytest -q` が exit 0（失敗 0 件）となる実行結果を TAS run に残し、本カードと MS-001 の Evidence/Status を更新する。失敗が残る場合は原因・対象テスト・解除条件を記録する。
