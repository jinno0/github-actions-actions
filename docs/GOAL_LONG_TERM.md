# github-actions-actions — 長期方針の見直し

<!-- BEGIN: GENERATED -->

計画確認日: 2026-12-21。基準: github-actions-actions @ a799a4615ba5605a41526a1c81b3e05bb4d3b950。
文書の役割: 本書は全体計画（長期計画）の正本。短期計画は [ORDER.md](../ORDER.md)、
実行単位と受入は [MILESTONES.md](MILESTONES.md)、現在のゴールは [GOAL.md](GOAL.md)、
専任ワーカー指示書は [DOT_WORKER_INSTRUCTIONS.md](DOT_WORKER_INSTRUCTIONS.md)。

## 目的と変更してはいけない条件

- 目的: 組織全体の開発効率と品質を向上させるための「AIネイティブなGitHub Actions」および
  「標準化ツール」を提供するハブとなること（[PURPOSE.md](../PURPOSE.md)）。
  Self-hosted runner 上の Claude Code CLI を活用した文脈理解型の自動化を実現する。
- 最終的な成果と判定範囲: 組織内の複数リポジトリで本リポの Actions が採用され、
  AI レビュー受入率が継続的に向上すること（PURPOSE.md 成功条件 / charter MET-001〜003）。
- 保護制約・資源・権限: [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) の不変原則
  （単一責任・組織横断再利用性・Composite Action のみ・Runner 管理は github-actions-hub の責務）。
  LOOP.md の禁止事項（push/deploy/秘密の取り扱い）を越えない。
- 他担当/外部システムとの責務境界: Workflow テンプレートは github-actions-templates、
  Runner 管理は github-actions-hub、dispatch・着地は TAS/AI Hub の実行基盤が担う。
  組織内プロジェクトへの実導入とレビュー実績の収集は外部依存であり、本リポ側は
  Actions・Example・Instruction・検証基盤の提供までを責務とする。

## 事業ゴールと計画IDの対応

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|L1|none（Task Packet に事業参照なし）|none|none|OI-20261221-327|`actions/`・`tests/`・`scripts/`・`.github/workflows/`|[品質基盤の安定化](#到達状態から逆算した段階) / [MS-001](MILESTONES.md#ms-001-時刻依存テストの解消とテストスイートのグリーン維持)|
|L2|none（Task Packet に事業参照なし）|none|none|none|`actions/`・`examples/`・`instructions/`・`metrics/`|[組織導入と採用フィードバック](#到達状態から逆算した段階) / [MS-002](MILESTONES.md#ms-002-組織導入と採用フィードバックの収集)|
|L3|none（Task Packet に事業参照なし）|none|none|none|`examples/`・`instructions/`・`ADOPTION_GUIDE.md`|[組織横断ロールアウト](#到達状態から逆算した段階) / [MS-003](MILESTONES.md#ms-003-組織横断ロールアウトと継続改善)|

IDはTask Packetまたは許可された事業正本の値だけを記す。今回の Task Packet には
`business_id` / `goal_id@revision` / `business_activity_id` の提供がないため、
事業参照は `none` とし、リポの既存目的（PURPOSE.md / charter.yml）へ接続する。
非公開IDや事業本文は追跡文書へ複製しない。
Plan IDはリポ内で一意に発行し、文言・commit・再試行で変更しない。同じ目的・事業参照の
既存IDがあれば再利用する。
この表のID列が計画キー（`repository ID + Business ID + Goal ID@Revision + Business Activity ID + Plan ID`）。未提供の事業IDはキーに入れない。別台帳や内容hashは作らない。HEAD、日付、説明文、Work状態はキーに含めない。
当該計画を再評価する条件: 上流ID/承認状態の変化、所有者による目的・制約の変更、
受入完了または失敗、計画スコープ内の新証拠、リンク欠落・重複の検出。計画キーと受入証拠が
有効でスコープ内に差分がなければ全体を再分析しない。

## 全体構造と現在地

|実際の経路/責務|コード・契約|実装/受入/運転の状態|証拠と観測日|残る原因|
|---|---|---|---|---|
|AI Actions の提供|13 Action（`actions/*/` + `_shared`/`lib`）|実装済み・Dry Run CI あり|`.github/workflows/`、各 `action.yml`（2026-12-21 観測）|継続的な品質維持|
|テストスイート|`tests/`（500件規模）|限定受入済み・一部時刻依存で失敗|基準版で `pytest -q`: 496 passed / 4 failed（2026-12-21 観測）|`test_generate_telemetry_report.py` と `test_calculate_acceptance_rate.py` の固定日付 fixture が現在時刻基準の期間フィルタと不整合|
|導入支援|各 `examples/*-example.yml`・`instructions/*.md`|実装済み|ディレクトリ現存（2026-12-21 観測）|—|
|品質メトリクス|`metrics/`・`scripts/calculate_acceptance_rate.py`|運転確認済み・定期更新の commit あり|直近 log が `chore: Update acceptance rate metrics` 連続（2026-12-21 観測）|実レビューの母数は組織導入に依存（外部）|
|組織導入・フィードバック|外部リポジトリ側の採用|未着手（外部依存）|PURPOSE.md Phase 3 の未達項目（2026-12-21 観測）|パイロット導入先とレビュー実績（>=20件）が外部決定|

## 以前の計画から変える判断

|以前の前提・順序|最新の事実|維持/変更/後回し/終了|理由・影響先|
|---|---|---|---|
|旧 ORDER/GOAL_PLAN/ROADMAP 系の計画文書が存在|基準版に該当ファイルなし（新規接続）|維持|移行対象の旧正本がないため新設。履歴・採否の喪失なし|
|テストスイートは安定している前提|基準版で4件が時刻依存で失敗|変更|時刻依存 fixture の解消を L1 の最優先 Work（WP-01）にする|
|導入・採用はリポ内作業で進められる前提|導入先・レビュー実績は外部決定|後回し|L2/MS-002 は外部待機として明示し、架空の ready Work を作らない|

古い成功・失敗はその候補/条件の記録として保持する。現在の仕様・実績へ付け替えない。

## 到達状態から逆算した段階

|段階|利用者が得る成果|必要な証拠|未達原因・依存|次の実行波に進む条件|
|---|---|---|---|---|
|L1 品質基盤の安定化|全 Actions が信頼できるテストで裏付けられ、利用者が導入判断できる|`pytest -q` が 0 failed、Dry Run CI グリーン、Example/Instruction の完備|時刻依存テスト4件の失敗|MS-001 の Work が done になること|
|L2 組織導入と採用フィードバック|パイロット導入先で Actions が実運用され、受入率の実績値が取れる|導入先リポジトリでの稼働記録、レビュー>=20件の受入率集計|導入先プロジェクトの選定と実運用（外部依存）|外部依存の解除。解除後に L2 の Work を具体化する|
|L3 組織横断ロールアウト|複数リポジトリへの展開と継続改善サイクル|採用リポジトリ数>=5、受入率>=75%|L2 の実績|L2 の受入後に計画を具体化する|

現在の実行波は [MILESTONES.md](MILESTONES.md) に約30分単位で定義する。
遠い段階の実装詳細は、入力・必要性が確定した時に分割する。
目的・保護条件以外の計画を変えるときは理由、影響する依存、再検証範囲を残す。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
