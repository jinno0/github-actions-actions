# MILESTONES — github-actions-actions

## Milestone: Phase 3 Stabilization & Adoption

PURPOSE.md の Phase 3（検証ワークフロー・導入ガイド・README整備は完了済み）の残課題
「導入とフィードバック収集に耐える品質の維持」を、テストスイートの恒常的緑化から進める。

### Work fix-telemetry-test-time-drift
Status: ready
Task: `python3 -m pytest -q` の失敗（tests/test_generate_telemetry_report.py の4件：日時固定フィクスチャが実行日より古くなり filter_events_by_period の期間内判定から外れる）と、tests/scripts/test_generate_review_quality_dashboard.py の収集エラー（scripts.generate_review_quality_dashboard の import 失敗）を修正する。日時依存のテストは現在時刻からの相対値を用いるように直し、import は実モジュールパスに合わせる。
Acceptance: `python3 -m pytest -q`（pytest.ini の addopts を含む既定実行）で failed 0・collection error 0 になること。日時依存の修正が今後も日経過で壊れない形（相対日時または freeze）であること。既存の成功テストを壊さないこと。

## Evidence

- 2026-12-14 観測: `python3 -m pytest -q -o addopts=` → 4 failed, 463 passed, 2 skipped（日時フィルタの assert 失敗）+ test_generate_review_quality_dashboard.py の ModuleNotFoundError による収集エラー。
