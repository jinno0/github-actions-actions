# ORDER — github-actions-actions 長期計画（正本）

[現在のゴール](docs/GOAL.md)

この文書が長期計画の内容の正本である。実行用の分解は [docs/MILESTONES.md](docs/MILESTONES.md)。
成果を受け入れる手順と必要な証拠は [評価](EVAL.md)。専任ワーカーの手順は [Dot](docs/DOT.md)。
初版: 2026-12-11（owner指示 OI-20261211-160、skill dot-milestone-loop で計画正本を新設）。OI-20261212-168 で MILESTONES の機械可読 Work 節を validator 形式へ修正。OI-20261212-224（attempt 5）以降は同じ Plan ID・計画ノード・Work 内容を再利用して再適用しているが、attempt 4〜8 の PR（#11〜#15）が main へ未着地のまま。OI-20261214-287（attempt 10）も計画キー・Work ID・受入条件は不変のまま、基準 commit と証拠の鮮度更新だけを行って再適用する。

## 既存目的との関係

- 存在目的（最上位）: [PURPOSE.md](PURPOSE.md) — AIネイティブなGitHub Actionsおよび標準化ツールを提供するハブ
- 不変制約: [SYSTEM_CONSTITUTION.md](SYSTEM_CONSTITUTION.md)（変更不可の絶対ルール）
- 製品マイルストーンの正本: [.concept/charter.yml](.concept/charter.yml)（MS-001 done、MS-002 active、MS-003 planned）
- 自律 run の命令: [LOOP.md](LOOP.md)（1 run = 1 改善、push/deploy/対外送信禁止）
- 日々の作業手順: [AGENTS.md](AGENTS.md)
- 本書は上記の目的・権限・予算を複製・変更しない。進行管理のみを担う。

## 事業ゴールと計画IDの対応

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|PLAN-GHA-001|none（Task Packet に事業参照の提供なし）|none|none|OI-20261214-287|actions/・metrics/・検証基盤・計画文書|MS-002 Stabilization & Adoption の実行分解と readiness 維持|

事業参照 ID は Task Packet に提供されなかったため `none` とし、リポの既存目的（PURPOSE.md・charter.yml）へ接続する。事業ゴールを創作して穴埋めしない。
本計画を再評価する条件: owner による目的・制約の変更、Task Packet の事業参照の提供、MS-002 の受入完了または失敗、計画スコープ内の新証拠が前提を崩す場合、リンク欠落・重複の検出。

## 到達点（2026-12-14 照合、基準 2c152c9）

- 13種の AI Actions が `action.yml`・example・instruction を備え、プロンプト使用の7 action が `templates/` を持つ（charter MS-001 done、INV-001/INV-002 相当を目視照合。auto-merge・bulk-merge-prs・bulk-rebase-prs・pr-review-enqueuer・publish-pr・review-auto-merge はプロンプトを持たず templates/ なし）
- Dry Run CI（`.github/workflows/test-all-actions.yml`・`test-with-dry-run.yml`）と pytest 基盤（`tests/`・`pytest.ini`）が存在する
- 受入率計測: `scripts/calculate_acceptance_rate.py`、`metrics/review_metrics.json`、`metrics/acceptance_rate.json`、ベースライン文書（2026-02-07）が存在する
- テレメトリー仕様とプライバシーポリシー: `docs/telemetry.md`（v1.0、opt-out・匿名化）
- メトリクス収集・集約ワークフロー: `.github/workflows/collect-metrics.yml`・`aggregate-metrics.yml`・`check-data-collection.yml`・`calculate-acceptance-rate.yml`

## 現状との差（ギャップ）

1. 実運用のレビュー受入率データがない — `metrics/review_metrics.json` の10件は `test-repo-1`/`test-repo-2` の fixture（2026-02）。2026-12-13 生成の `metrics/acceptance_rate.json`（commit 2c152c9）は `action=unknown`・`suggestions_made=0`・entries 11 で実レビュー未計測。ベースライン文書も NO DATA を記録。MET-002（受入率>=70%・レビュー20件以上）の判定材料が未確保。
2. パイロット導入実績がリポ内で確認できない — 採用リポジトリ数の観測経路が未確立（charter MS-002 の deliverable）。
3. 実環境エラー率<5% の観測根拠がない — telemetry の集約結果が未着地。
4. 計画・ゴールの入口文書は attempt 4（OI-20261212-168、commit 53b9dd9）で validator の3行形式へ修正済みで、attempt 5 以降も内容は validator を通る。未解決の差は公開側のみ — PR #10〜#15 が main へ未着地のため、公開 commit 上では計画正本がまだ存在しない。本適用は内容を再利用して専用 branch から再公開する。

## 長期到達点

組織内の複数リポジトリでこれらの Actions が採用され、AIレビュー受入率が継続的に向上する（PURPOSE 成功条件）。計測目標は charter MS-003（採用リポジトリ数>=5・受入率>=75%）。

## 優先順・依存・出口条件

現行の状態と個別の受入条件は [マイルストーン](docs/MILESTONES.md)。

1. MS-002 受入率データ経路の健全化 — 実レビューの outcome が action 帰属で記録される状態にする。
2. MS-002 パイロット導入 — owner が対象リポジトリを決定する判断材料を整備する。
3. MS-002 実環境安定性の観測 — telemetry 集約結果を Acceptance へ照合する。
4. MS-003 Organization-wide Rollout — MS-002 の受入後に進める。

製品の出口条件は MS-002〜MS-003 の受入条件がすべて満たされること。

## 次の一手

[docs/MILESTONES.md](docs/MILESTONES.md) の ready Work（WP-01: 受入率データ収集経路の現状照合）を [GOAL](docs/GOAL.md) の Next Action から指す。WP-01 の判定表で欠測原因が確定したら WP-02（1境界の修正）を ready にする。

## 更新手順

1. 目的、優先順、依存、移行条件、次の一手に変化があれば ORDER.md を更新する。評価手順や判断条件に変化があれば EVAL.md と既存の参照を同じ変更で更新する。
2. docs/MILESTONES.md を編集する — 各 MS 節の Outcome / Acceptance / Evidence / Status と Dependencies / Next、各 WP の状態を整合させる。`### Work <ID>` の直下は `Status:`・`Task:`・`Acceptance:` の3行だけにする（TAS ready gate の機械形式）。
3. docs/GOAL.md を同じ変更で更新する — Next Action が MILESTONES の一意な `Status: ready` Work ID を指す状態を保つ。
4. 検証する — 相対リンク先の実在、`Status: ready` の一意性、GOAL→Work の参照解決を確認する。
5. commit する — 変更ファイルのみを `git add` して 1 件コミットする。push・deploy・PR 作成・merge は実行器の任務と harness の既存経路に従う。

## 根拠と制約

- 根拠: PURPOSE.md、SYSTEM_CONSTITUTION.md、.concept/charter.yml、LOOP.md、AGENTS.md、metrics/ と .github/workflows/ の実測（基準 2c152c9）。
- 制約: push / force-push / deploy / リリース操作・秘密の読み出し・本番 API 実呼び出しの禁止、1 run = 1 改善（LOOP.md 禁止事項に従う）。他リポのファイル編集は禁止。
