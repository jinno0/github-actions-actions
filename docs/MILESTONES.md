# MILESTONES — github-actions-actions

長期計画の正本: [.concept/charter.yml](../.concept/charter.yml) と [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。目的は [PURPOSE.md](../PURPOSE.md)。
本書は現在の実行状態を持つ milestone 台帳であり、詳細計画の重複管理はしない。

## MS-001: MVP: 13種のAI Actionsを提供・検証完了

Status: achieved
根拠: charter.yml MS-001（status: done）。13種の AI Actions・instructions/・examples/ が揃い、pytest suite は回帰対象として維持されている。

## MS-002: Stabilization & Adoption

Status: active
根拠: charter.yml MS-002（status: active、priority P0）。パイロット導入・受入率ベースライン（>=20件の実レビュー）・品質ゲートの緑化が受入条件。
次の作業: pytest suite は 2026-12-21 に全パスへ復帰済み。残る実行可能作業は収集状態の検証（下記 Ready Work）。実パイロットからのレビューデータ収集は実利用を伴う外部依存であり、自律 run の範囲外。

## MS-003: Organization-wide Rollout

Status: planned
根拠: charter.yml MS-003（status: planned、priority P1）。採用リポジトリ数>=5・受入率>=75% が受入条件。MS-002 の受入後に開始する。

## Ready Work

### Work verify-review-metrics-baseline
Status: ready
Task: `metrics/review_metrics.json`（現存・test-repo エントリのみ）と収集経路（`scripts/collect_metrics.py`・`.github/workflows/check-data-collection.yml`・`scripts/calculate_acceptance_rate.py`）を現物で再検証し、`docs/data_collection_diagnosis.md` の「File Missing」記述と `metrics/acceptance-rate-baseline-2026-02-07.md` を検証済みの現状（件数・出所・実レビュー 0 件）へ更新し、ベースライン算出を阻む残ブロッカーを1つ特定して明記する。
Acceptance: 両文書が現物の件数と出所を反映し、残ブロッカーが具体的に1件明記されること。`pytest` が全パスを維持し、検証に使ったコマンドと結果を本書の Evidence に記録すること。

### Evidence: verify-review-metrics-baseline
- 観測: 2026-12-21、`python3 -c "import json; d=json.load(open('metrics/review_metrics.json'))"` で 10 件、すべて repo_id が `test-repo-*` のテストエントリ。
- 乖離: `docs/data_collection_diagnosis.md`（2026-02-07 時点）は「metrics/review_metrics.json does not exist」と記載するが、commit 49e2829 で同ファイルが追加済み — 文書と実装の不一致（LOOP.md 候補優先度3）。

## Completed Work

### Work fix-failing-pytest-test
Status: done
Task: `pytest` で失敗していた4件（tests/test_generate_telemetry_report.py の3件と tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data）の原因を特定し最小修正で解消する。
Acceptance: 修正対象テストが PASSED になり `pytest` 全体が全パスすること。

### Evidence: fix-failing-pytest-test
- 原因: フィクスチャが「今日=2026-02-04」の固定日付で書かれており、7日間のローリングウィンドウから時間経過で外れた time bomb。実装側のフィルタは正しい。
- 修正: 4テストのタイムスタンプを `datetime.now(UTC)` 基準の相対値へ変更（tests/test_generate_telemetry_report.py, tests/test_calculate_acceptance_rate.py）。
- 検証: 2026-12-21、`pytest` が 4 failed / 496 passed → 全パスへ回復したことを同一 worktree で確認。
