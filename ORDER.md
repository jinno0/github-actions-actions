# ORDER — github-actions-actions 短期計画

<!-- BEGIN: GENERATED -->

長期計画（全体計画）: [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)
現在のゴール・次アクション: [docs/GOAL.md](docs/GOAL.md)
小作業・受入条件: [docs/MILESTONES.md](docs/MILESTONES.md)
専任ワーカー指示書: [docs/DOT.md](docs/DOT.md)

計画基準: 2026-12-20 / commit 01227b1eb13e27e30d99e7da4999218c832c4e08

## 計画ノード

### 計画ノード1: MS-002安定化 — テストスイート緑化

- **Plan ID**: `P-STABILIZE-2026-12`
- **事業参照**: Business ID / Goal ID@Revision / Business Activity ID = none（Task Packetに許可済み事業IDの提供なし。リポ正本 PURPOSE.md・.concept/charter.yml の目的に接続）
- **向かう到達点**: charter MS-002（Stabilization & Adoption）の品質ゲート再稼働 — `pytest` が0 failedで回帰検証可能な状態
- **直近の成果**: MS-001 完了（13種のComposite Actions・instructions/・examples/ 整備済み、charter status=done）
- **現状の障害**: 2026-12-20 観測 `pytest -q` = 4 failed / 496 passed @ 01227b1。失敗は metrics/telemetry スクリプトのテスト4件
- **順序**:
  1. `W1`: 失敗テスト4件の原因修正（受入条件は [docs/MILESTONES.md](docs/MILESTONES.md) の `W1`）
  2. W1完了後: 受入率ベースライン計測などMS-002継続作業を次の計画見直しで分割する（外部依存: レビュー実績の蓄積）
- **制約**: SYSTEM_CONSTITUTION.md の不変原則（Composite Actionのみ・セキュリティ最優先）、charter work_policy（max_files_changed=25, max_loc_add/del=800, quality_gates=lint+test）、Human-in-the-Loop
- **再評価条件**: 上流事業IDの付与、所有者による目的/制約変更、W1受入完了・失敗、スコープ内の新証拠による前提崩壊

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
