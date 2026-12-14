# MILESTONES — github-actions-actions 長期計画とマイルストーン

長期計画の内容の正本は [`ORDER.md`](../ORDER.md) である。MS の ID・acceptance は [.concept/charter.yml](../.concept/charter.yml) を出典とし、状態と受入記録は本書で管理する。優先順・依存・出口条件の概観は ORDER.md、評価手順と証拠の扱いは [EVAL.md](../EVAL.md) を参照する。WP は Dot が参照する下位作業カードで、別の milestone 状態を管理しない。Status 変更時は `ORDER.md`・`docs/GOAL.md` も同じ変更で整合させる。

## MS-001: MVP — 13種のAI Actionsを提供・検証完了

Outcome: AIネイティブ開発を加速するための基本 Actions セットを安定提供する。

Acceptance: charter MS-001 の指定条件（pytest 全件 PASS、INV-001: 全 Actions が action.yml の必須フィールドを持つ、INV-002: 全 Actions に example と instruction が存在する）。

Evidence: charter status=done（2026-02-08 更新）。基準 `2c152c9` で13 action が `action.yml`・`examples/{name}-example.yml`・`instructions/{name}.md` を持ち、プロンプト使用の7 action が `templates/` を持つことを照合済み（auto-merge・bulk-merge-prs・bulk-rebase-prs・pr-review-enqueuer・publish-pr・review-auto-merge は templates/ なし＝プロンプト不使用）。pytest の現行実行結果は docs-only 適用のため未実測。

Status: achieved

Dependencies: なし

Next: なし（完遂。履歴保持のため記録）。

## MS-002: Stabilization & Adoption

Outcome: パイロット導入を通じて Actions の安定性を検証し、フィードバックに基づき改善する。

Acceptance: 全 Actions が実環境で安定動作（エラー率<5%）、AIレビュー受入率>=70%・レビュー件数>=20。

Evidence: pending — `metrics/review_metrics.json` の10標本は `test-repo-1`/`test-repo-2` の fixture（最新 2026-02-07）。`metrics/acceptance_rate.json`（2026-12-13 生成、commit 2c152c9）は `action=unknown`・`suggestions_made=0`・entries 11 で実レビュー未計測。ベースライン文書（2026-02-07）も NO DATA を記録。収集経路の欠測原因は WP-01 で特定する。

Status: in_progress

Dependencies: MS-001。

Next: WP-01 で収集経路の欠測原因を特定する。実レビューデータが揃うまで受入判定を保留する。

## MS-003: Organization-wide Rollout

Outcome: 組織全体への展開と継続的改善サイクルを確立する。

Acceptance: 採用リポジトリ数>=5、AIレビュー受入率>=75%、INV-003（新規 Action 追加時は Example/Instruction/テストが必須）。

Evidence: pending — 採用リポジトリ数の観測経路が未確立。

Status: planned

Dependencies: MS-002。

Next: MS-002 受入後に、導入先と運用知見から詳細化する。

<!-- BEGIN: GENERATED (dot-milestone-loop, OI-20261214-287) -->

## Plan ID と Work ID

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|PLAN-GHA-001|MS-002 Stabilization & Adoption の実行分解と readiness 維持|WP-01 / WP-02 / WP-03 / WP-04|

canonical plan が適用される WP の `Plan Ref` はこの表の Plan ID を一つだけ指す。事業参照は Task Packet に未提供のため、リポ既存目的から接続する。

## Work packages supporting MS-002

依存: `WP-01 → WP-02`、`WP-01 → WP-03`、`WP-03 → WP-04`。WP-01 は収集経路の現状照合（調査/判定）、WP-02 は特定した欠測の最小修正、WP-03 はパイロット導入の owner 判断材料整備、WP-04 は外部導入後の実計測（外部待ち）。Dot の現行指示は [`DOT.md`](DOT.md) から本書の WP-01〜WP-04 を参照する。各 WP の readiness 宣言は末尾の `## Work` 節にある `### Work <ID>` が正本（機械可読形式）。

### 作業カード

#### WP-01 | 受入率データ収集経路の現状照合と欠測原因の特定（約30分・調査/判定）

- **主旨**: MET-002 の判定材料（受入率>=70%・レビュー20件以上）がない。どの収集段階で実レビューが落ちているかを分けることが、修正（WP-02）と導入判断（WP-03）の前提。
- **Plan Ref**: PLAN-GHA-001（Task Packet に事業参照 ID の提供はなく、リポ既存目的から接続）
- **ゴール・成果物**: MS-002 Evidence への判定表 — 4ソース（`metrics/review_metrics.json`・`metrics/acceptance_rate.json`・telemetry 集約経路・`.github/workflows/collect-metrics.yml` / `check-data-collection.yml`）ごとの観測結果・欠測原因分類・解除条件。
- **入力・対象**: `metrics/review_metrics.json`、`metrics/acceptance_rate.json`、`scripts/calculate_acceptance_rate.py`、`.github/workflows/`、`docs/telemetry.md`、`actions/` 配下の telemetry emit（存在すれば）。
- **作業**: (1) `python3 scripts/calculate_acceptance_rate.py` を実行し出力を保存する。(2) `review_metrics.json` の標本が fixture のみかを repo_id・timestamp で判定する。(3) telemetry emit と集約 workflow の経路で action 名・suggestions が失われる点を file:line で特定する。(4) 各ソースを「fixture のみ / action 未帰属 / 未発火 / 未観測 / 外部依存」に分類し、判定表を MS-002 Evidence に記録する。実装の修正はしない。
- **完了条件（事前AC）**: MS-002 の Evidence に4ソース全ての観測値と原因分類があり、各判定が実測コマンド出力または file:line を引用する。「調査中」だけで終わらせない。
- **必要検証・証拠**: `git diff docs/MILESTONES.md` で判定表の追記を確認する。pytest 実行は不要（観測・文書成果物）。
- **依存・着手条件**: なし。現行 worktree の読み取りと metrics スクリプト実行のみ。
- **担当・変更範囲**: 本リポの `docs/MILESTONES.md`（MS-002 Evidence）のみ。他リポの編集・外部送信は範囲外。
- **待ち・失敗・再開**: 収集経路が外部システム依存と確定したら、そのソースを「外部依存」として解除条件を記録して waiting。他に ready な WP がなければ未完了で停止する。
- **条件付き不要の判定**: 同等の判定表が既に正本に存在する場合のみ not_needed。
- **機械可読エントリ**: 末尾 `## Work` 節の `### Work WP-01` が本カードの readiness 宣言である（内容は同一）。

#### WP-02 | WP-01 で特定した収集経路の欠測を1境界だけ修正する（約30分・実装）

- **主旨**: 判定された欠測原因のうち影響の小さい1境界を閉じ、閉じなかったものを明示的に残す。
- **Plan Ref**: PLAN-GHA-001
- **ゴール・成果物**: WP-01 の判定表で指定された欠測1件の最小修正と、その修正を示す検証結果。
- **入力・対象**: WP-01 の判定表（未束縛 — WP-01 完了まで ready ではない）。
- **作業**: 判定表の上位1件に対し、既存規約で最小修正を実装し、該当する最小検証を実行する。他の欠測は本WPでは増やさない。
- **完了条件（事前AC）**: 修正に対応する検証（既存 pytest または dry-run 検証）が exit 0。既存テストを壊さない（壊れたら修正するか変更を取り消す）。
- **必要検証・証拠**: `python3 -m pytest -q`（または該当部分の最小実行）の終了コードと件数、差分。
- **依存・着手条件**: WP-01 done、または同等の既存判定表。未確定なら waiting（入力未確定を ready にしない）。
- **担当・変更範囲**: 本リポの収集経路コード・ワークフロー記述のみ。LOOP.md の禁止事項を越えない。
- **待ち・失敗・再開**: 修正が外部認証・本番 workflow 実行を要するなら waiting と解除条件を残す。同一原因の再試行規律は既存契約を適用。
- **条件付き不要の判定**: 判定表の全欠測が外部依存と確定した場合のみ not_needed。

#### WP-03 | パイロット導入先の owner 判断材料を整備する（decision preparation・約30分）

- **主旨**: MS-002 のパイロット導入は owner の対象選定が必要。判断に必要な根拠・限定した選択肢・推奨を先に整備し、決定待ちの停滞を解消する。
- **Plan Ref**: PLAN-GHA-001
- **ゴール・成果物**: `docs/decisions/ms-002-pilot-decision.md` — パイロット導入先の判断準備メモ。
- **入力・対象**: `ORDER.md`、`PURPOSE.md`（採用目標）、`examples/pilot-workflow-template.yml`、`ADOPTION.md`、`ADOPTION_GUIDE.md`、WP-01 の判定表（メトリクスが機能する Action の判別に使用）。
- **作業**: ①根拠（採用目標・導入テンプレートの存在・計測経路の健全性）、②限定選択肢（導入対象リポジトリ候補を3案以内）、③推奨案と理由、④owner が答えるべき判断項目をメモにまとめる。導入・外部送信・owner 代行の決定は行わない。
- **完了条件（事前AC）**: `docs/decisions/ms-002-pilot-decision.md` が追跡ファイルとして存在し、根拠・限定選択肢（3案以内）・推奨・必要な判断の4節を持つ。`test -f docs/decisions/ms-002-pilot-decision.md` が exit 0。
- **必要検証・証拠**: ファイル存在と見出し構成の確認、引用した正本パスの実在、推奨が根拠節の証拠だけから導かれること。
- **依存・着手条件**: WP-01 done（どの Action のメトリクスが機能するかの判定を推奨根拠に使う）。
- **担当・変更範囲**: 本リポの docs/ 配下のみ。peer repo の編集・外部送信は範囲外。
- **待ち・失敗・再開**: 完了時は、owner へ判断を渡す後続 Work または根拠付き所有者判断 Work を同じ公開 commit 上で ready にし、GOAL の単一ポインタを移す。
- **条件付き不要の判定**: owner が既に導入先を確定している、または同等の判断準備文書が正本に存在する場合のみ not_needed。

#### WP-04 | 実環境導入後の受入率・安定性を計測する（外部待ち・約30分）

- **主旨**: MS-002 の受入判定材料（受入率>=70%・20件・エラー率<5%）は実運用データが前提であり、導入実績がなければ計測できない。
- **Plan Ref**: PLAN-GHA-001
- **ゴール・成果物**: パイロット運用後の review_metrics / telemetry 集約結果と、MS-002 Acceptance への照合記録。
- **入力・対象**: owner 確定のパイロット導入と集約された実メトリクス。現在未束縛。
- **作業**: 集約経路の実出力を Acceptance と照合し、充足/不足を記録する。データ未到来は waiting とする。
- **完了条件（事前AC）**: レビュー件数・受入率・エラー率の実測値が記録され、未達なら不足と次の解消条件を示す。fixture 標本を実績として数えない。
- **必要検証・証拠**: `python3 scripts/calculate_acceptance_rate.py` の実出力、集約 workflow の実行結果または記録。
- **依存・着手条件**: WP-03 の owner 決定と実際の導入・運用実績。導入実績がなければ waiting。
- **担当・変更範囲**: 本リポの計測成果の記録のみ。外部リポへの導入操作は owner の判断と既存の許可された経路に従う。
- **待ち・失敗・再開**: 導入未実施・データ未到来は waiting と解除条件（パイロット稼働・集約実行）を記録する。
- **条件付き不要の判定**: MS-002 Acceptance を満たす実データが既にある場合のみ not_needed。

### 実行・再計画規則

- 状態語: `pending / ready / in_progress / waiting / done / not_needed`。計画時点で WP-01 は `Status: ready`、WP-02〜WP-03 は依存により `pending`、WP-04 は外部導入待ちの `waiting`。実行時に main/PR/run と AC を照合して状態を復元する。
- WP は約30分の能動作業・必要検証・配達準備を含む。長い処理の起動と結果回収は分け、run/CI/実走待ちは別計上する。
- WP-02 が not_needed の場合（全欠測が外部依存）は WP-03 へ進み、WP-01 の判定表を根拠に残す。WP-04 が not_needed の場合（実データ既存）は MS-002 の受入照合へ直接進む。
- 比較/holdout は現行 AC に要求がないため現時点では対象外。将来比較を AC に入れる場合、比較対象の実行・判定を独立 WP に先に追加する。
- runtime checkpoint・raw 証拠は既存 execution store/PR/CI に保存し、計画へ日誌を積まない。実行時刻・hash・PR/run/backend は source から取得し、未知値を補完しない。
- 目的/資源/権限の変更は owner の現行決定がある場合だけ行い、影響 WP と再検証を更新する。他担当の active 成果を二重発行しない。
- この実行波の終了条件は WP-01〜WP-03 が AC と許可済み配達 gate を満たすこと。WP-04 は外部条件待ちであり、待ちを完了へ混ぜない。

## Work

TAS ready gate の機械可読エントリ。各 `### Work <ID>` の直下は `Status:`・`Task:`・`Acceptance:` の3行のみを置き、詳細は対応する作業カードを参照する。`Status: ready` は常に1件だけとし、GOAL の Next Action が指す。

### Work WP-01
Status: ready
Task: 受入率データ収集経路（`metrics/review_metrics.json`・`metrics/acceptance_rate.json`・telemetry 集約経路・`.github/workflows/collect-metrics.yml` および `check-data-collection.yml`）を照合し、実レビューが受入率計測に到達しない段階を特定する。`python3 scripts/calculate_acceptance_rate.py` を実行して出力を保存し、`review_metrics.json` の標本が fixture（`test-repo-1`/`test-repo-2`）のみかを repo_id・timestamp で判定し、telemetry emit と集約 workflow で action 名・suggestions が失われる点を file:line で特定する。各ソースを「fixture のみ / action 未帰属 / 未発火 / 未観測 / 外部依存」に分類した判定表を `docs/MILESTONES.md` の MS-002 Evidence に記録する。実装の修正は行わない。
Acceptance: `docs/MILESTONES.md` の MS-002 Evidence に4ソースすべての観測値と原因分類の判定行があり、各判定が実測コマンド出力または file:line を引用する。`git diff docs/MILESTONES.md` で判定表の追記が確認できる。

### Work WP-02
Status: pending
Task: WP-01 の判定表で特定された欠測原因のうち影響の小さい1境界を、既存規約で最小修正する（入力は WP-01 の判定表に束縛される）。
Acceptance: 修正に対応する検証（既存 pytest または dry-run 検証）が exit 0 で、既存テストを壊していない。

### Work WP-03
Status: pending
Task: `docs/decisions/ms-002-pilot-decision.md` にパイロット導入先の判断準備メモを作る — 根拠・限定選択肢（3案以内）・推奨・owner が答えるべき判断の4節を WP-01 の判定表を根拠に整備する。
Acceptance: `test -f docs/decisions/ms-002-pilot-decision.md` が exit 0 で、根拠・限定選択肢（3案以内）・推奨・必要な判断の4節を持つ。

### Work WP-04
Status: waiting
Task: パイロット導入・運用実績の到来後、集約された review_metrics / telemetry の実出力を MS-002 Acceptance と照合し、充足/不足を記録する。
Acceptance: レビュー件数・受入率・エラー率の実測値が記録され、未達なら不足と次の解消条件を示す。fixture 標本を実績として数えない。

## 編集メモ

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
人間の追記はこの節に書く。`## Work` 節の `### Work <ID>` 直下3行形式（Status/Task/Acceptance）は機械検証の対象なので変更しない。
<!-- END: HUMAN -->
