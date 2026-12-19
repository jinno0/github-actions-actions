# MILESTONES — github-actions-actions マイルストーンと小作業

長期計画の内容の正本は [ORDER.md](../ORDER.md)（Plan ID: PLAN-GAA-001）。本書は実行用分解であり、状態と受入条件は各 MS 節で管理する。現在のゴールと次の1件は [GOAL.md](GOAL.md)、ワーカー標準指示は [DOT.md](DOT.md)。製品マイルストーンの元正本は [.concept/charter.yml](../.concept/charter.yml)（MS-001 done / MS-002 active / MS-003 planned）で、本書の MS-003・MS-004 はその受入条件を参照する。Status 変更時は ORDER.md・GOAL.md・REPO_METADATA.json を同一コミットで整合させる。

Plan-Status: in_progress

<!-- BEGIN: GENERATED (dot-milestone-loop, OI-20261214-315) -->

## Work packages supporting MS-002

以下の WP は MS-002（テスト基盤の安定化）の実行用下位分解であり、独立した milestone や別の状態正本ではない。各 WP の `Plan Ref` は ORDER.md の PLAN-GAA-001 を一つだけ指す。状態は各 WP の受入条件を使って実行時に判定する。

依存: `WP-01 → WP-02`。WP-01 は現在失敗している4テストを同一原因（固定日付 fixture の窓外れ）で修正する。WP-02 は WP-01 done に依存し、残る固定日付リテラルと now-relative フィルタの交点を分類する discovery 作業。Dot の現行指示は [DOT.md](DOT.md) から本書の WP-01〜WP-02 を参照する。

### 作業カード

#### WP-01 | 時間依存 fixture の4件のテスト失敗を修正する（約30分）

- **主旨**: LOOP.md の候補優先順位1位（pytest 失敗を落ちる1件から直す）に従い、緑のテストスイートを回復して後続の全改善を可能にする。
- **Plan Ref**: PLAN-GAA-001（Task Packet に事業参照 ID の提供はなく、リポ既存目的から接続）
- **ゴール・成果物**: 4件の失敗テストが pass し、`python3 -m pytest -q` が exit 0 になる commit 1件。
- **入力・対象**: `tests/test_generate_telemetry_report.py`（`TestFilterEventsByPeriod.test_filter_by_recent_days`、`TestFilterEventsByPeriod.test_filter_handles_invalid_timestamps`、`TestIntegration.test_full_workflow_with_sample_data`）、`tests/test_calculate_acceptance_rate.py`（`TestCliInterface.test_main_with_sample_data`）。実装側の参照面は `scripts/generate_telemetry_report.py` の `filter_events_by_period` と `scripts/calculate_acceptance_rate.py` の期間 cutoff。
- **作業**: 失敗 fixture の固定日付（`2026-02-0x`）を実行時刻基準の相対生成（例: `datetime.now(UTC) - timedelta(...)`）へ変えるか、当該テストへ期間を明示指定して4件を緑にする。既存テストを壊さず、実装コード（scripts/）・フィルタ仕様・assertion 強度を変更しない。
- **完了条件（事前 AC）**: 指定4テストが pass し、`python3 -m pytest -q` が exit 0 で失敗0件となる。差分は tests/ 配下のみ。新 fixture は壁時計の特定日に依存せず将来任意日で同一結果を再現できる。
- **必要検証・証拠**: `python3 -m pytest -q` の終了値と件数、変更ファイル一覧（`git diff --name-only` が tests/ のみ）。
- **依存・着手条件**: なし（`Status: ready`）。LOOP.md の禁止事項（push・deploy・対外送信・秘密読出し等）と「1 run = 1 改善」を守る。
- **担当・変更範囲**: 本リポジトリの tests/ 配下のみ。他リポ・実装コードは範囲外。
- **待ち・失敗・再開**: 修正でも失敗が残るなら原因を残課題に記し、変更を取り消すか修正して未完了で停止。完了時は WP-02 を同じ公開 commit 上で `Status: ready` にし、GOAL の `## Next Action` を移す。
- **条件付き不要の判定**: 基準 commit 上で4件が既に pass する場合のみ not_needed（その根拠を記録）。
- **機械可読エントリ**: 直下の `### Work WP-01` が本カードの readiness 宣言である（内容は同一）。

#### WP-02 | tests/ 内の残存固定日付 fixture を分類する（discovery・約30分）

- **主旨**: 4件の失敗と同型の固定日付リテラルが他5ファイルにも残る。現在は pass するが将来窓外れとなる潜在失敗を、新しい失敗が起きる前に分類・可視化する。
- **Plan Ref**: PLAN-GAA-001（Task Packet に事業参照 ID の提供はなく、リポ既存目的から接続）
- **ゴール・成果物**: `docs/decisions/test-date-fixture-audit.md` — 固定日付使用箇所の分類判定表。
- **入力・対象**: `git grep -n '2026-02-0' -- tests/` の6ファイルを起点に、time-window フィルタ経路（`filter_events_by_period`・period cutoff）を通る全テスト。
- **作業**: 各使用箇所を file:line で列挙し、「要修正（失火条件・日付つき）/ フィルタ非適用で安全」に分類した判定表を記録する。修正コードは書かない（判定結果から後続 WP を起こす）。
- **完了条件（事前 AC）**: `docs/decisions/test-date-fixture-audit.md` が追跡ファイルとして存在し、調査対象の全箇所が分類を持ち、「要修正」行に file:line と失火条件がある。
- **必要検証・証拠**: `test -f docs/decisions/test-date-fixture-audit.md` が exit 0、`git grep -n '要修正' -- docs/decisions/` が一致する。
- **依存・着手条件**: WP-01 done（同一 tests/ 領域での書込み競合を避けるため直列化）。
- **担当・変更範囲**: 本リポジトリの docs/decisions/ 新規ファイルのみ。
- **待ち・失敗・再開**: 対象ファイルやフィルタ経路が大きく変わっていたら差分を記録して判定表を作り直す。
- **条件付き不要の判定**: WP-01 完了時に固定日付リテラルが全て解消済みの場合のみ not_needed。
- **機械可読エントリ**: 直下の `### Work WP-02` が本カードの readiness 宣言である（内容は同一）。

### Work WP-01
Status: ready
Task: tests/test_generate_telemetry_report.py の3件（TestFilterEventsByPeriod.test_filter_by_recent_days・test_filter_handles_invalid_timestamps・TestIntegration.test_full_workflow_with_sample_data）と tests/test_calculate_acceptance_rate.py の1件（TestCliInterface.test_main_with_sample_data）は、固定日付 fixture（2026-02-0x）が now-relative フィルタ窓を外れて失敗している。fixture を実行時刻基準の相対値へ変えるか当該テストへ期間を明示指定して、実装側のフィルタ仕様を変えずに4件を pass させる。変更は tests/ のみ。assertion 弱化・テスト削除で緑化しない。
Acceptance: 指定4テストが pass し、`python3 -m pytest -q` が exit 0 で失敗0件となる。差分は tests/ 配下のみで scripts/・actions/ は無変更。新 fixture は壁時計の特定日に依存せず、将来任意日で同一結果を再現できる。

### Work WP-02
Status: pending
Task: tests/ 内に残る固定日付リテラル（起点: `git grep -n '2026-02-0' -- tests/` の6ファイル）と time-window フィルタ（filter_events_by_period・period cutoff）を通る全テストを照合し、現在は pass するが将来の日付で窓外れとなる潜在失敗を file:line 付きで列挙し、「要修正（失火条件つき）/ フィルタ非適用で安全」に分類した判定表を docs/decisions/test-date-fixture-audit.md に記録する。修正コードは書かない。
Acceptance: docs/decisions/test-date-fixture-audit.md が追跡ファイルとして存在し、調査対象の全箇所が分類と file:line を持ち、全「要修正」行に失火条件が記される。`test -f docs/decisions/test-date-fixture-audit.md` が exit 0。

### 実行・再計画規則

- 状態語: `pending / ready / in_progress / waiting / done / not_needed`。done には AC と必要な配達 gate が要る。
- WP は約30分の能動作業・必要検証・配達準備を含む。長い処理の起動と結果回収は分け、run/CI/実走待ちは別計上する。
- WP-01 が not_needed（既に緑）の場合、WP-02 は依存解消により着手可否を再判定する — 前段 not_needed で永久に ready にならない依存は作らない。
- 比較/holdout は現行 AC に要求がないため対象外。将来比較を AC に入れる場合、比較対象の実行・判定を独立 WP に先に追加する。
- runtime checkpoint・raw 証拠は既存の execution store/PR/CI に置き、計画へ日誌を積まない。実行時刻・hash・PR/run/backend は source から取得し、未知値を補完しない。
- 追加修正片は親 WP に束縛する。無関係な backlog を増やさない。
- この実行波の終了条件: WP-01・WP-02 が done または not_needed で確定し、MS-002 の受入条件を満たすこと。

<!-- END: GENERATED -->

## MS-001: 計画基盤整備

Outcome: 長期計画正本（ORDER.md）・実行用分解（本書）・現在ゴール（GOAL.md）・ワーカー標準指示（DOT.md）・メタデータ投影（REPO_METADATA.json）が整備され、継続更新できる状態になる。

Acceptance: `git hash-object -- ORDER.md docs/GOAL.md` の実測値が REPO_METADATA.json の `long_term.source_hash`・`short_term.source_hash` と一致し、GOAL.md の `## Next Action` が `Milestone Work: [WP-01](MILESTONES.md#work-wp-01)` 形式で `### Work WP-01`（`Status: ready`）へ解決する。

Evidence: 2026-12-14 OI-20261214-315 で初版を整備し、hash 実測とリンク解決を確認した。

Status: achieved

Dependencies: なし

Next: 状態変更時は ORDER.md・本書・GOAL.md・REPO_METADATA.json を同一コミットで整合させる。

## MS-002: テスト基盤の安定化

Outcome: `python3 -m pytest -q` が緑（exit 0・失敗0件）で全 Action が検証可能になり、固定日付 fixture の潜在失火箇所が分類済みになる。

Acceptance: WP-01 の4テストが pass して全 suite が exit 0、かつ WP-02 の判定表 `docs/decisions/test-date-fixture-audit.md` が全固定日付箇所を分類する。

Evidence: 2026-12-14 時点で `pytest -q` が 4 failed / 496 passed（python3.13・pytest 8.4.2・`--no-cov`・基準 `2c152c9`）。失敗は固定日付 fixture の窓外れ（同一原因）。

Status: in_progress

Dependencies: MS-001。

Next: [WP-01](#work-wp-01) を実行し、完了時は WP-02 を ready にして GOAL の Next Action を移す。

## MS-003: 採用・テレメトリー証拠（charter MS-002）

Outcome: パイロット導入を通じて Actions の安定性を実測で検証できる（charter MS-002 の受入: 実環境エラー率<5%、AI レビュー受入率≥70%・レビュー≥20件）。

Acceptance: 実パイロットリポジトリでの Actions 実行記録と `metrics/review_metrics.json` への実データ蓄積を照合し、charter MS-002 の受入条件を評価する。

Evidence: pending（`docs/data_collection_diagnosis.md` が「実パイロットなし・実テレメトリー収集なし」を記録。`metrics/review_metrics.json` は test-repo データのみ）。

Status: blocked

Dependencies: 外部 — 組織内パイロット導入と実テレメトリー収集（本リポ内の実装では解消不能）。

Next: 外部依存が解消されたら証拠の所在を特定する discovery WP を置く。同じ判断依頼を繰り返さない。

## MS-004: 組織展開（charter MS-003）

Outcome: 組織内の複数リポジトリで Actions が導入され、継続的改善サイクルが確立する（charter MS-003 の受入: 採用≥5 repo・受入率≥75%、INV-003 の新規 Action 構造必須化）。

Acceptance: charter MS-003 の対象数を満たす採用記録と INV-003 準拠の新規 Action 追跡を照合する。

Evidence: pending

Status: planned

Dependencies: MS-003。

Next: MS-003 の実測証拠が揃った後に展開候補を選ぶ。

## MS-005: 計画保守とメタデータ鮮度の維持

Outcome: ORDER.md・本書・GOAL.md・REPO_METADATA.json の内容と参照の整合が維持され、canonical observer が新鮮な計画状態を返す。

Acceptance: 状態変更のたびに `git hash-object` 実測と REPO_METADATA.json の `source_hash` が一致し、GOAL の Next Action が ready な `### Work` へ解決する。

Evidence: 2026-12-14 の初版整備で一致を確認。

Status: in_progress

Dependencies: MS-001。

Next: 各 WP の状態確定ごとに同一コミットで整合を確認する。
