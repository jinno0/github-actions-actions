# AI Hub Actions — マイルストーンと小作業

計画基準: 2026-12-14 / default commit `2c152c935b824c466f8991a0f40a7ecd71efa866`。
長期方針: [planning/LONG_TERM_DIRECTION.md](planning/LONG_TERM_DIRECTION.md)。着手する一手: [GOAL.md](GOAL.md)。ワーカー指示: [DOT.md](DOT.md)。目的: [PURPOSE.md](../PURPOSE.md)。実行規律: [LOOP.md](../LOOP.md)。
状態はこの基準時点の観測であり、実行時にmain/PR/runから再確認する。

## Plan ID と Work ID

| Plan ID | 計画ノード | Work IDs |
|---|---|---|
| GAA-P001 | 検証スイートの緑化と保守（[LONG_TERM_DIRECTION](planning/LONG_TERM_DIRECTION.md#gaa-p001-検証スイートの緑化と保守)） | GAA-W001-telemetry-tests-green, GAA-W002-acceptance-rate-cli-test |
| GAA-P002 | 採用状況の観測とフィードバック収集（[LONG_TERM_DIRECTION](planning/LONG_TERM_DIRECTION.md#gaa-p002-採用状況の観測とフィードバック収集)） | （実行Work未定・waiting） |

各Workカードの `Plan Ref` はこの表のPlan IDを一つだけ指す。計画ノードの内容はLONG_TERM_DIRECTIONが正本で、ここでは実行Workへの参照だけを持つ。

## マイルストーン

### MS-001 検証スイートの緑化と保守

- 利用者が得る能力・成果: クリーンな環境で全テストが緑のまま保守できる。
- 対象WP: GAA-W001, GAA-W002。完了ゲート: 失敗0件のpytest実行証拠。標準作業枠: 2枠×約30分。

### MS-002 採用状況の観測とフィードバック収集

- 利用者が得る能力・成果: 導入状況が測定でき、フィードバックが次改善に使える。
- 対象WP: 未定。完了ゲート: 対象repo別の導入状態観測とフィードバック記録。標準作業枠: 別途分割。

依存: GAA-W001 と GAA-W002 は独立した失敗原因（telemetry レポートの期間フィルタ系 3件と acceptance-rate CLI の入力読込系 1件）で、並行に着手できる。書き込むファイルが重ならないためread/write競合はない。
MS-002 は対象repoごとの導入判断という外部依存が残るため waiting とし、このrepoの実行では着手しない。

## 作業カード

Work ID: GAA-W001-telemetry-tests-green
Plan Ref: GAA-P001

### Work GAA-W001-telemetry-tests-green

Status: ready
Task: tests/test_generate_telemetry_report.py の失敗3件（TestFilterEventsByPeriod::test_filter_by_recent_days・test_filter_handles_invalid_timestamps・TestIntegration::test_full_workflow_with_sample_data）を、scripts/generate_telemetry_report.py の期間フィルタ・時刻解析ロジックを調べて解消する。基準commit 2c152c9 のクリーン環境（PYTHONPATH空）観測では全体 4 failed / 496 passed / 2 skipped。テスト側の期待を下げて緑化せず、実装側の原因を特定して修正する。変更範囲は scripts/generate_telemetry_report.py と、原因がテスト側の実装不整合にある場合のみ該当テスト。
Acceptance: PYTHONPATH を空にした環境で `python3 -m pytest -q -o addopts="--tb=short -q"` を実行し、tests/test_generate_telemetry_report.py の全テストがpassし、全体の失敗が GAA-W002 対象の1件のみになること。既存のpassしているテストを壊さないこと。LOOP.md の規律（最小変更・1 run 1 改善・push禁止・時間超過なら時間分割）に従い、修正内容と検証結果をcommitとこのカードの状態に記録すること。

### 補足・証拠（GAA-W001）

- 観測（2026-12-14、commit 2c152c9、host jinno-living）: `PYTHONPATH= python3 -m pytest -q -o addopts="--tb=short -q"` → 4 failed / 496 passed / 2 skipped。
- test_filter_by_recent_days の失敗例: `assert len(filtered) == 1` に対し `len([]) == 0`（フィルタ結果が空）。
- 未解決の原因特定はこのWorkの実行内容であり、ここでは実装修正を済ませた扱いにしない。

Work ID: GAA-W002-acceptance-rate-cli-test
Plan Ref: GAA-P001

### Work GAA-W002-acceptance-rate-cli-test

Status: ready
Task: tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data の失敗を、scripts/calculate_acceptance_rate.py の CLI main の入力読込経路を調べて解消する。観測された失敗は、期待値 `66.67%`（2/3承認）に対して実出力が `Acceptance Rate: 0.0% / Total Reviews: 0` となり、サンプルデータが main に渡っていないこと。テストの期待値を緩めない。変更範囲は scripts/calculate_acceptance_rate.py と、原因がテスト側の呼び出し形式不整合にある場合のみ該当テスト。
Acceptance: PYTHONPATH を空にした環境で `python3 -m pytest -q tests/test_calculate_acceptance_rate.py -o addopts="--tb=short -q"` が全件passし、同じ環境での全体実行でも失敗0件になること。既存のpassしているテストを壊さないこと。LOOP.md の規律に従い、修正内容と検証結果をcommitとこのカードの状態に記録すること。

### 補足・証拠（GAA-W002）

- 観測（2026-12-14、commit 2c152c9、host jinno-living）: 同一実行の失敗4件のうちの1件。
- GAA-W001 と独立した原因であり、GAA-W001 完了後に着手しても、並行して着手してもよい。

## 完了と再計画

- 1WPは1振る舞い・1課題。設計だけで実装をdoneにしない。doneには上のAcceptanceの検証実行と証拠を要する。
- pending/ready/in_progress/waiting/done/not_neededを区別する。MS-002は waiting（外部の導入判断待ち。解除条件: 対象repoでの導入判断・フィードバック記録の整備）。waiting を完了へ混ぜない。
- 実行時刻・commit/hash・PR・run は実行時に取得する。欠測を0や成功へ埋めない。
- 追加修正片は親WP（GAA-W001/W002）に束縛する。無関係なbacklogを増やさない。
- 目的・資源・保護制約を守り、計画変更の理由と影響する再検証を残す。
- 現在の実行波（MS-001）の終了条件: GAA-W001・GAA-W002 のAcceptanceがともに検証済みで、クリーン環境での全体pytest失敗が0件。次の波（MS-002）への移行は waiting の解除条件に従う。