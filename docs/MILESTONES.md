# github-actions-actions — マイルストーンと小作業

<!-- BEGIN: GENERATED -->

計画基準: 2026-12-23 / 9176554211164d78963cfc8e41296106c9265742。
長期方針: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。実装・受入正本: [pytest.ini](../pytest.ini), [tests/](../tests/), [.concept/charter.yml](../.concept/charter.yml)。
専任ワーカー: [DOT.md](DOT.md)。
状態はこの基準時点の観測であり、実行時に main/PR/run から再確認する。

## 構造と実行する範囲

本実行波は PLAN-MS-002（MS-002 Stabilization & Adoption）に属し、tests/ と scripts/ のみを対象とする。actions/, instructions/, examples/ は変更しない。組織内採用（.audit/proposal PR-006）とレビュー実数の拡大（GAP-003）は owner/組織側の行動待ちであり、本実行波の対象外。

## Plan ID と Work ID

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|PLAN-MS-002|[GOAL_LONG_TERM.md](GOAL_LONG_TERM.md) MS-002 Stabilization & Adoption|w-fix-stale-test-dates, w-envconfig-coverage|

canonical plan が適用される Work カードの `Plan Ref` はこの表の Plan ID を一つだけ指す。事業ゴールの内容やIDは ORDER 側に置き、ここでは計画ノードへの参照だけを保持する。

## マイルストーン

|ID|利用者が得る能力・成果|対象WP|完了ゲート|標準作業枠|
|---|---|---|---|---|
|ms-002|導入判断に使える緑のテストスイートと品質証拠|w-fix-stale-test-dates, w-envconfig-coverage|`pytest -q` が全件 PASS し、coverage.json が再生成される|2枠|
|ms-003|5件以上の組織内採用と継続改善|未定義（後続実行波）|採用リポジトリ数>=5、受入率>=75%|—|

依存: w-envconfig-coverage は w-fix-stale-test-dates の done 後に着手（同一 suite の緑化を先に確定させる）。
外部待ち（本実行波外の状態）: 組織内採用0件（GAP-001）とレビュー実数20件未満（GAP-003）は owner/組織側のアウトリーチと実運用待ち。解除条件: 採用実績またはレビュー実績の公開可能な証拠が確認できた時。

2枠×約30分は標準枠の単純和。外部待ち・追加修正・実走超過は別で、暦時間保証や大ゴールの残工数ではない。

## 作業カード

### w-fix-stale-test-dates
Status: ready
Task: tests/test_generate_telemetry_report.py と tests/test_calculate_acceptance_rate.py で失敗している4件の時刻依存テストについて、固定日付リテラル（2026-02-03/2026-02-04 等）を実行時刻基準の相対タイムスタンプ生成へ置き換える。production 側の scripts/generate_telemetry_report.py と scripts/calculate_acceptance_rate.py の公開挙動は変更しない。
Acceptance: `pytest -q` が exit 0（4件の FAILED が解消され、他の496件が全て PASS のまま）。修正後のテストに現在を「直近」とみなす固定日付リテラルを残さない。

### w-envconfig-coverage
Status: waiting
Task: scripts/env_config.py（2026-12-23 実測カバレッジ 47.83%、missing 44-49, 62-71）に対する pytest テストを tests/ に追加し、主要な設定読み取り分岐を通す。
Acceptance: `pytest -q` が exit 0 で、カバレッジ出力の env_config.py 行が >= 70%。

## 依存と待機条件

- w-envconfig-coverage は w-fix-stale-test-dates が done になり suite が緑になったら ready にする。同一 tests/ 領域のため並行せず逐次で進める。
- GAP-001（採用0件）・GAP-003（レビュー実数不足）の解除条件: owner/組織側の実績証拠。本実行波では新たな readiness/decision Work を置かない。

## 完了と再計画

- 1WPは1振る舞い・1課題・1境界。pending/ready/in_progress/waiting/done/not_needed を区別する。done には AC と必要な配達ゲートが要る。
- 実行時刻・commit/hash・PR・run 等は実行元から取得する。欠測を0で埋めない。
- 追加修正片は親WPに束縛し、目的・成果・AC・依存を保つ。無関係な backlog を増やさない。
- 現在の実行波の終了条件: w-fix-stale-test-dates が done。残りは外部依存に局所化するため、完了後は ORDER / GOAL を次の証拠が出るまで待機状態へ更新する。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
