# github-actions-actions — 長期方針の見直し

<!-- BEGIN: GENERATED -->

計画確認日: 2026-12-23。基準: github-actions-actions @ 9176554211164d78963cfc8e41296106c9265742。
文書の役割: 長期計画(本文書) → 短期計画 ORDER.md → Work と受入条件 docs/MILESTONES.md → 現在の一手 docs/GOAL.md → ワーカー指示 docs/DOT.md。

## 目的と変更してはいけない条件

- 目的: 組織全体の開発効率と品質を向上させる「AIネイティブなGitHub Actions」および標準化ツールのハブを提供する（PURPOSE.md）。組織共通 Composite Actions の信頼できる唯一のソースとなる（SYSTEM_CONSTITUTION.md）。
- 最終的な成果と判定範囲: 組織内の複数リポジトリでの採用、AIレビュー受入率の継続的向上（PURPOSE.md 成功条件）。範囲は Composite Actions の実装・Action単位テスト・バージョン管理に限定する。
- 保護制約・資源・権限: SYSTEM_CONSTITUTION.md の5原則（単一責任・組織横断再利用・バージョン固定・セキュリティ最優先・ドキュメント駆動）。Human-in-the-Loop（最終決定は人間または人間が設定した閾値）。既存 Action の inputs 削除・非互換な動作変更は禁止。
- 他担当/外部システムとの責務境界: 再利用可能 Workflow テンプレートは github-actions-templates、Runner 管理と Action 設計方針は github-actions-hub の責務（SYSTEM_CONSTITUTION.md「役割分担」）。本リポは Composite Action の実装のみを担う。

## 事業ゴールと計画IDの対応

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|PLAN-MS-002|none（Task Packetに事業参照なし）|none|none|OI-20261223-235|scripts/, tests/, metrics/, actions/|MS-002 Stabilization & Adoption|
|PLAN-MS-003|none（Task Packetに事業参照なし）|none|none|OI-20261223-235|instructions/, examples/, actions/|MS-003 Organization-wide Rollout|

事業参照はTask Packetに提供されていないため `none` とし、リポの既存目的（PURPOSE.md / .concept/charter.yml の MS-002, MS-003）に接続する。事業本文や非公開IDは複製しない。
Plan IDはリポ内で一意に発行し、文言・commit・再試行で変更しない。同じ目的・事業参照の既存IDがあれば再利用する。
この表のID列が計画キー（`repository ID + Business ID + Goal ID@Revision + Business Activity ID + Plan ID`）。未提供の事業IDはキーに入れない。HEAD、日付、説明文、Work状態はキーに含めない。
当該計画を再評価する条件: 所有者による目的・制約の変更、.concept/charter.yml の milestone 状態変更、受入完了または失敗、計画スコープ内の新証拠が前提を崩す場合、リンク欠落・重複の検出。計画キーと受入証拠が有効でスコープ内に差分がなければ全体を再分析しない。

## 全体構造と現在地

|実際の経路/責務|コード・契約|実装/受入/運転の状態|証拠と観測日|残る原因|
|---|---|---|---|---|
|13種の Composite Actions|actions/*/action.yml|実装済み・Dry Run検証|.concept/charter.yml MS-001 done、.github/workflows/test-all-actions.yml|—|
|Action/スクリプト単位テスト|tests/, pytest.ini, pyproject.toml|--cov-fail-under=70 / fail_under=80 を運用中|2026-12-23 実測: 496 pass / 4 fail、coverage 86.96%|tests の固定日付(2026-02-04)が陳腐化し時刻依存 assertion が失敗|
|品質メトリクス収集|metrics/, scripts/|収集・集計は運転中|chore: Update acceptance rate metrics の定期 commit|レビューサンプル実数は外部実運用依存（GAP-003）|
|組織内採用|instructions/, examples/, ADOPTION.md|導入資材は完備、採用0件|.audit/proposal/roadmap.md GAP-001（2026-02-09観測）|直接アウトリーチはowner/組織側の行動が必要でrepo内作業では解消しない|

## 以前の計画から変える判断

|以前の前提・順序|最新の事実|維持/変更/後回し/終了|理由・影響先|
|---|---|---|---|
|GAP-002: カバレッジ78.15% < 80%が未達（2026-02-09 audit）|2026-12-23 実測 86.96%（fail_under=80 達成）|終了|tests/scripts/ 配下のテスト追加で解消済み。残課題は新規4件のテスト失敗|
|全テスト463件PASS（charter MS-001 の証拠）|2026-12-23 実測 496 pass / 4 fail|変更|時刻依存 fixture の陳腐化。修正 Work を docs/MILESTONES.md に配置|
|PR-006 直接アウトリーチによる採用打破|採用0件が継続、repo内で解消可能な新証拠なし|後回し|owner/組織行動待ち。解除条件はマイルストーン状態に保持|

## 到達状態から逆算した段階

|段階|利用者が得る成果|必要な証拠|未達原因・依存|次の実行波に進む条件|
|---|---|---|---|---|
|MS-002: Stabilization & Adoption|組織が安心して導入できる緑のスイートと品質証拠|pytest 全件 PASS、受入率>=70% の実測継続|時刻依存テスト失敗（repo内で解消可能）、採用実績（外部依存）|現行実行波の ready Work が done|
|MS-003: Organization-wide Rollout|5件以上の採用と継続改善ループ|採用リポジトリ数>=5、受入率>=75%|MS-002 の採用実績が前提|外部採用の実績が確認できた時|

現在の実行波は docs/MILESTONES.md に約30分単位で定義する。
遠い段階の実装詳細は、入力・必要性が確定した時に分割する。
目的・保護条件以外の計画を変えるときは理由、影響する依存、再検証範囲を残す。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
