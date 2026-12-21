# github-actions-actions — マイルストーンと小作業

<!-- BEGIN: GENERATED -->

計画基準: 2026-12-21 / a799a4615ba5605a41526a1c81b3e05bb4d3b950。
長期方針: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。実装・受入正本: [PURPOSE.md](../PURPOSE.md)・[.concept/charter.yml](../.concept/charter.yml)。
専任ワーカー: [DOT_WORKER_INSTRUCTIONS.md](DOT_WORKER_INSTRUCTIONS.md)。
状態はこの基準時点の観測であり、実行時にmain/PR/runから再確認する。

## 構造と実行する範囲

本リポは AI ネイティブな Composite Action 群（`actions/`）とその検証基盤
（`tests/`・`scripts/`・`.github/workflows/`・`examples/`・`instructions/`）を担う。
現在の実行波は L1「品質基盤の安定化」のみ。L2「組織導入と採用フィードバック」は
導入先プロジェクトの選定と実運用レビューという外部依存のため待機。L3 は L2 後。

## Plan ID と Work ID

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|L1|[品質基盤の安定化](GOAL_LONG_TERM.md#到達状態から逆算した段階)|WP-01|
|L2|[組織導入と採用フィードバック](GOAL_LONG_TERM.md#到達状態から逆算した段階)|（外部依存解除後に具体化）|
|L3|[組織横断ロールアウト](GOAL_LONG_TERM.md#到達状態から逆算した段階)|（L2 受入後に具体化）|

canonical planが適用されるWorkカードの `Plan Ref` はこの表のPlan IDを一つだけ指す。該当する計画がないWorkは `Plan Ref: none (<理由>)` とする。事業ゴールの内容やIDはORDER側に置き、ここでは計画ノードへの参照だけを保持する。

## マイルストーン

|ID|利用者が得る能力・成果|対象WP|完了ゲート|標準作業枠|
|---|---|---|---|---|
|MS-001|テストスイートが常時グリーンで、Actions の変更可否を信頼して判断できる|WP-01|`pytest -q` が 0 failed|1枠|
|MS-002|パイロット導入先で Actions が実運用され、受入率の実測値が得られる|—|導入先での稼働記録とレビュー>=20件の受入率集計|未定（外部依存）|
|MS-003|組織内の複数リポジトリへ展開され、継続改善が回る|—|採用リポジトリ数>=5、受入率>=75%|未定（L2 後）|

独立して進められる作業: 現行の実行波は WP-01 の1件のみで並行作業なし。
1枠×約30分は標準枠の単純和。
外部待ち・追加修正・実走超過は別で、暦時間保証や大ゴールの残工数ではない。

## MS-001: 時刻依存テストの解消とテストスイートのグリーン維持

Outcome: 期間フィルタや集計ウィンドウに依存するテストが現在時刻の変化で壊れず、
`pytest -q` が安定して 0 failed となる。
Acceptance: 基準版で失敗した4件（`TestFilterEventsByPeriod.test_filter_by_recent_days`・
`TestFilterEventsByPeriod.test_filter_handles_invalid_timestamps`・
`TestIntegration.test_full_workflow_with_sample_data`・
`TestCliInterface.test_main_with_sample_data`）を含む全テストが合格し、
プロダクションコード（`scripts/`）の公開振る舞いは変えない。
Evidence: 基準版での観測 `496 passed / 4 failed`（2026-12-21、本 worktree の `pytest -q --no-cov` 実行）。
Status: in_progress
Dependencies: なし。テストコードのみの変更で完結する。
Next: WP-01 の受入後、MS-001 を achieved とし、GOAL の Next Action を次の独立作業または `none` へ更新する。

### Work WP-01
Status: ready
Task: tests/test_generate_telemetry_report.py と tests/test_calculate_acceptance_rate.py で、固定日付 fixture が現在時刻基準の期間フィルタと不整合となり失敗している4件のテストを、実行時刻に相対的な fixture 生成へ修正する。プロダクションコードの振る舞いは変えない。
Acceptance: `pytest -q` が 0 failed で終了する。失敗していた4件が合格し、既存の合格テストを壊さない。変更はテスト側の日付生成の最小差分にとどめる。

### WP-01 の計画参照と補足

- Plan Ref: L1
- ゴール・成果物: グリーンなテストスイート（失敗0件の pytest 実行結果）。
- 入力・対象: `tests/test_generate_telemetry_report.py`、`tests/test_calculate_acceptance_rate.py`、参照先 `scripts/generate_telemetry_report.py`・`scripts/calculate_acceptance_rate.py`（変更しない）。
- 失敗観測: `test_filter_by_recent_days`（`2026-02-04` を「本日」と仮定した固定日付が cutoff 外）、`test_filter_handles_invalid_timestamps`（同上）、`test_full_workflow_with_sample_data`（固定期間のサンプルが期間外）、`test_main_with_sample_data`（同様に期間フィルタで 0 件）。
- 依存・着手条件: なし。既存権限内で実施可能。
- 担当・変更範囲: `tests/` のみ。`scripts/` の公開振る舞い・外部送信・配備は対象外。
- 待ち・失敗・再開: 修正方針がプロダクション変更を要する場合は WP を blocked にし、根拠を本節に記録する。
- 条件付き不要の判定: 先行して別担当が同一修正を着地済みなら `not_needed` とし、その commit を記録する。

## MS-002: 組織導入と採用フィードバックの収集

Outcome: パイロット導入先のリポジトリで Actions が実運用され、AI レビュー受入率の
実測ベースライン（目安20件以上のレビュー）が確立される。
Acceptance: 導入先リポジトリでの稼働記録と、`metrics/` の既存集計経路で算出した
受入率>=70%の実測値が残る。
Status: blocked
Dependencies: 導入先プロジェクトの選定と実運用はリポ外の決定に依存（外部待機）。
Next: 導入先が確定し稼働記録が得られた時点で、集計対象と計測手順を Work へ具体化する。

## MS-003: 組織横断ロールアウトと継続改善

Outcome: 組織内の複数リポジトリで Actions が採用され、導入ガイド・ベストプラクティス・
カスタムルールの蓄積が回る。
Acceptance: charter MS-003 の条件（採用リポジトリ数>=5、AI レビュー受入率>=75%）。
Status: planned
Dependencies: MS-002 の受入。
Next: MS-002 受入後に Work 分割を行う。

## 完了と再計画

- 1WPは1振る舞い・1課題・1境界。設計が成果のWPを除き、設計だけで実装をdoneにしない。
- pending/ready/in_progress/waiting/done/not_neededを区別する。doneにはACと必要な配達ゲートが要る。
- 長い実走は起動と結果回収を分け、結果未取得はwaiting。完了taskと有効証拠を再利用する。
- 条件付き前段がnot_neededの場合、後段の経路は各WPの補足に従う。永久にreadyにならない依存を作らない。
- 実行時刻・commit/hash・PR・run・backend等は実行元から取得する。欠測を0で埋めない。
- runtime進捗とraw証拠は既存の実行基盤（chain の run 記録）に置く。
- 追加修正片は親WPに束縛し、目的・成果・AC・依存を保つ。無関係なbacklogを増やさない。
- 目的・資源・保護制約を守り、計画変更の理由と影響する再検証を残す。
- 現在の実行波の終了条件: WP-01 が done または根拠付き blocked/not_needed となり、GOAL の Next Action が更新された時点。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
