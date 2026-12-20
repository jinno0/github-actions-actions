# github-actions-actions — 長期方針

<!-- BEGIN: GENERATED -->

計画確認日: 2026-12-20。基準: github-actions-actions @ 01227b1eb13e27e30d99e7da4999218c832c4e08。
文書の役割: 本書=全体計画（長期）。[ORDER.md](../ORDER.md)=短期計画、[MILESTONES.md](MILESTONES.md)=Work ID・受入条件、[GOAL.md](GOAL.md)=現在のゴールと次アクション、[DOT.md](DOT.md)=専任ワーカー指示書。

## 目的と変更してはいけない条件

- 目的: 組織全体の開発効率と品質を向上させる「AIネイティブなGitHub Actions」および「標準化ツール」を提供するハブとなる（[PURPOSE.md](../PURPOSE.md)、[.concept/charter.yml](../.concept/charter.yml) north_star）。
- 最終的な成果と判定範囲: charter の success_metrics（MET-001: 全ActionsがDry Run検証をパスしテストカバレッジ>=70%維持、MET-002: 組織内複数リポジトリで採用・AIレビュー受入率>=70%、MET-003: 全ActionsにExampleとInstruction完備）。判定範囲は本リポジトリの `actions/` `examples/` `instructions/` `scripts/` `tests/` `metrics/`。
- 保護制約・資源・権限: [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)（Composite Actionのみ・組織横断再利用・バージョン固定・セキュリティ最優先・ドキュメント駆動）、charter work_policy（max_cycles=5, max_files_changed=25, max_loc_add/del=800、quality_gates=lint+test）、Human-in-the-Loop（最終決定は人間または設定閾値）。
- 他担当/外部システムとの責務境界: 再利用Workflowテンプレートは github-actions-templates、Runner管理は github-actions-hub の責務（憲法 非目標）。TAS/ai-hub が dispatch・着地を担い、本リポの LOOP.md が bounded task の実行規律を持つ。

## 事業ゴールと計画IDの対応

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|P-STABILIZE-2026-12|none（Task Packetに事業IDの提供なし）|none（同上）|none（同上）|none（事業receipt未提供。実行指示は OI-20261221-41）|tests/, scripts/, metrics/ の品質ゲート復旧|[ORDER.md](../ORDER.md) 計画ノード1（MS-002安定化: テスト緑化）|

IDはTask Packetまたは許可された事業正本の値だけを記す。今回のTask Packetには business_id / goal_id@revision / business_activity_id の提供がないため `none` とし、リポの既存目的（PURPOSE.md / charter）に接続する。共有できないIDはtracked fileへ出さない。
Plan IDはリポ内で一意に発行し、文言・commit・再試行で変更しない。同じ目的・事業参照の既存IDがあれば再利用する。
この表のID列が計画キー（`repository ID + Business ID + Goal ID@Revision + Business Activity ID + Plan ID`）。未提供の事業IDはキーに入れない。別台帳や内容hashは作らない。HEAD、日付、説明文、Work状態はキーに含めない。
当該計画を再評価する条件: 上流の事業ID/revision/承認状態の変化、所有者による目的・制約変更、W1の受入完了または失敗、計画スコープ内の新証拠が前提を崩す場合、共通契約変更、リンク欠落・重複の検出。計画キーと受入証拠が有効でスコープ内に差分がなければ全体を再分析しない。

## 全体構造と現在地

|実際の経路/責務|コード・契約|実装/受入/運転の状態|証拠と観測日|残る原因|
|---|---|---|---|---|
|13種のComposite Actions|actions/*/action.yml|実装済み（MS-001 done）|charter MS-001 status=done|-|
|導入ガイド・利用例|instructions/, examples/|実装済み|charter MS-001 / AGENTS.md構造標準|-|
|品質ゲート（pytest）|tests/, scripts/, pytest.ini|証拠不足→失敗観測|2026-12-20 観測: `pytest -q` = 4 failed / 496 passed @ 01227b1|test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data、test_generate_telemetry_report.py 3件の失敗|
|レビュー品質メトリクス|metrics/, scripts/calculate_acceptance_rate.py, scripts/generate_telemetry_report.py|限定受入済み（スクリプト実装済み・テスト失敗中）|同上|失敗テストの解消が受入率ベースライン計測の前提|
|Dry Run CI検証|.github/workflows/test-all-actions.yml|運転確認済み（構造・YAML・モック実行）|AGENTS.md Dry Run検証節|-|

## 以前の計画から変える判断

|以前の前提・順序|最新の事実|維持/変更/後回し/終了|理由・影響先|
|---|---|---|---|
|旧ORDER/ROADMAP/GOAL_PLANによる計画|該当ファイル不在（本コミットで初回の正本化）|維持（移行対象なし）|docs/GOAL_LONG_TERM.md・ORDER.mdを新設。旧パスの参照互換は不要|
|MS-002 active のまま直進可能|pytest 4件失敗が品質ゲートをブロック|変更（まず緑化を最優先）|受入率ベースライン計測より先にテスト復旧が必要。ORDER.md・MILESTONES.mdへ反映|

古い成功・失敗はその候補/条件の記録として保持する。現在の仕様・実績へ付け替えない。

## 到達状態から逆算した段階

|段階|利用者が得る成果|必要な証拠|未達原因・依存|次の実行波に進む条件|
|---|---|---|---|---|
|A: 品質ゲート緑化（現在の実行波）|CI/ローカルでpytestが信頼できる状態|`pytest -q` 0 failed（496 passed維持）|上記4件の失敗テスト|W1 done|
|B: 受入率ベースライン（MS-002継続）|AIレビュー受入率>=70%の判定が可能|metrics/ の20件以上のレビュー計測|パイロット導入・レビュー実績の蓄積（外部依存）|段階A完了後、実実績データが揃い次第|
|C: 組織横断展開（MS-003）|採用リポジトリ数>=5、受入率>=75%|導入実績・受入率メトリクス|段階Bの成果と組織内導入|段階B完了|

現在の実行波は [MILESTONES.md](MILESTONES.md) に約30分単位で定義する。
遠い段階の実装詳細は、入力・必要性が確定した時に分割する。
目的・保護条件以外の計画を変えるときは理由、影響する依存、再検証範囲を残す。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
