# github-actions-actions — マイルストーン

長期の正本は [PURPOSE.md](../PURPOSE.md) と [.concept/charter.yml](../.concept/charter.yml)（MS-001 done / MS-002 active / MS-003 planned）。実行ポインタは [GOAL.md](GOAL.md) の `## Next Action`、ワーカー手順は [DOT.md](DOT.md)。

## MS-002: Stabilization & Adoption

Outcome: パイロット導入を通じて Actions の安定性を検証し、改善する。
Acceptance: 全Actionsが実環境で安定動作（エラー率<5%）、AIレビュー受入率>=70%・レビュー件数>=20（charter MS-002）。
Status: in_progress
Evidence: 2026-12-17 時点で `pytest -q` は 500 passed / 2 skipped（coverage 90.04%>=70%）で全件緑。`ruff check .` は 7 件のエラー（tests/ 配下の F401×5・UP035×1・UP006×1）で未達。MS-002 の外部受入（パイロット導入・レビュー20件以上）はリポ外の利用データ待ち（metrics/review_metrics.json はテストデータ10件のみ）。

### Work GAA-001
Status: done
Task: `pytest -q` で失敗していた tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data と tests/test_generate_telemetry_report.py の3件（test_filter_by_recent_days / test_filter_handles_invalid_timestamps / test_full_workflow_with_sample_data）を修正する。原因は固定日付 2026-02 系のサンプルデータがスクリプトの相対期間フィルタ（7d）の窓外に老化したことで、テストを現在時刻基準の動的タイムスタンプへ修正する。
Acceptance: `pytest -q` が全件 PASS する（2026-12-17: 500 passed / 2 skipped で検証済み）。

### Work GAA-002
Status: ready
Task: `ruff check .` で報告される7件のlintエラーを修正する。tests/integration/test_review_and_merge_integration.py の UP035（typing.Dict→dict の import 変更）と UP006、tests/scripts/test_generate_review_quality_dashboard.py の F401×2、tests/scripts/test_test_data_collection.py の F401×3。`ruff check . --fix` で6件を自動修復し、残りを手修正する。
Acceptance: `ruff check .` が exit 0 で終了し、`pytest -q` が引き続き全件 PASS する。

## 残る外部依存

MS-002 の受入には、パイロットプロジェクトへの導入・実環境での安定動作検証・AIレビュー20件以上の収集が必要で、リポ内の作業だけでは完了できない。GAA-002 完了後に実行可能な内部作業が残らなければ、`Active Goal: none`（REPO_METADATA.json short_term: waiting-for-goal）へ移行する。
