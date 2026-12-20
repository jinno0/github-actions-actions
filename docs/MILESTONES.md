# github-actions-actions — マイルストーンと小作業

<!-- BEGIN: GENERATED -->

計画基準: 2026-12-20 / 01227b1eb13e27e30d99e7da4999218c832c4e08。
長期方針: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。実装・受入正本: [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md), [.concept/charter.yml](../.concept/charter.yml), [pytest.ini](../pytest.ini)。
専任ワーカー: [DOT.md](DOT.md)。短期計画: [ORDER.md](../ORDER.md)。
状態はこの基準時点の観測であり、実行時にmain/PR/runから再確認する。

## 構造と実行する範囲

品質ゲート（`pytest` / `tests/`・`scripts/`）は本リポジトリの責務。Action実装（`actions/`）はMS-001で完了済み、今回の実行波の対象外。受入率ベースライン（`metrics/`）はW1完了後の次波で、レビュー実績の蓄積が外部依存となる。

## Plan ID と Work ID

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|P-STABILIZE-2026-12|[ORDER.md](../ORDER.md) 計画ノード1（MS-002安定化: テスト緑化）|W1|

canonical planが適用されるWorkカードの `Plan Ref` はこの表のPlan IDを一つだけ指す。該当する計画がないWorkは `Plan Ref: none (<理由>)` とする。事業ゴールの内容やIDはORDER側に置き、ここでは計画ノードへの参照だけを保持する。

## マイルストーン

|ID|利用者が得る能力・成果|対象WP|完了ゲート|標準作業枠|
|---|---|---|---|---|
|M1-TESTGREEN|CI/ローカルでpytestが緑となり、品質ゲートによる回帰検証が再び機能する|W1|`python3 -m pytest -q` が 0 failed（既存496 passedを維持）|1枠|

W1 → M1-TESTGREEN（1件のみ、他Workへの依存なし）。

独立して進められる作業: W1のみ（並行Workなし。`tests/`・`scripts/` への書込みはW1に束縛）。
1枠×約30分は標準枠の単純和。外部待ち・追加修正・実走超過は別で、暦時間保証や大ゴールの残工数ではない。

## Work 一覧

### W1
Status: ready
Task: `python3 -m pytest -q` で失敗する4件（tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data、tests/test_generate_telemetry_report.py::TestFilterEventsByPeriod::test_filter_by_recent_days・test_filter_handles_invalid_timestamps、tests/test_generate_telemetry_report.py::TestIntegration::test_full_workflow_with_sample_data）の失敗原因を特定し、テストまたはスクリプト側の最小修正で解消する
Acceptance: `python3 -m pytest -q` が 0 failed で終了し、既存の496 passedを維持する。skip追加・assertion弱化・coverage低下による緑化は認めない

## 作業カード: W1 詳細

- **主旨**: 品質ゲートが赤のままではMS-002の受入率計測・導入拡大の証拠を積めない。緑化は全後続作業の前提。
- **Plan Ref**: P-STABILIZE-2026-12
- **ゴール・成果物**: `pytest -q` が0 failedで終了する状態のコード差分を含むcommit（PR経由で着地）
- **入力・対象**: tests/test_calculate_acceptance_rate.py、tests/test_generate_telemetry_report.py、scripts/calculate_acceptance_rate.py、scripts/generate_telemetry_report.py、metrics/ のサンプルデータ
- **作業**: 失敗を再現 → 各失敗の原因（データフィルタ・タイムスタンプ処理・CLI出力の仕様不一致）を特定 → 最小差分で修正 → 再実行
- **完了条件（事前AC）**: 上記 Acceptance と同一（0 failed・496 passed維持・緑化手段の制約）
- **必要検証・証拠**: 修正後の `python3 -m pytest -q` 出力（0 failed）をPRまたはrunログに残す
- **依存・着手条件**: なし。HEAD 01227b1 で直接着手可能（失敗は本コミットで再観測済み）
- **担当・変更範囲**: tests/ と scripts/ のみ。CIワークフロー・憲法・actions/ は変更しない
- **待ち・失敗・再開**: 修正不能な失敗原因が残る場合は観測ログと再現手順を保存し waiting にする
- **条件付き不要の判定**: 同一コミット上で既に0 failedが確認できた場合は not_needed とし、観測証拠を記録する

## 完了と再計画

- 1WPは1振る舞い・1課題・1境界。doneにはACと必要な配達ゲート（PR・CI）が要る。
- pending/ready/in_progress/waiting/done/not_neededを区別する。結果未取得はwaiting。
- 実行時刻・commit/hash・PR・run・backend等は実行元から取得する。欠測を0で埋めない。
- runtime進捗とraw証拠は既存のrun記録・PRログに置く。新しい台帳は作らない。
- 現在の実行波の終了条件: W1 が AC 通り done（M1-TESTGREEN 達成）。次波（受入率ベースライン）は ORDER.md の再評価で分割する。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
