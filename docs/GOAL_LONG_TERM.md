# github-actions-actions — 長期方針の見直し

計画確認日: 2026-12-21 (Asia/Tokyo)。基準: github-actions-actions @ 01227b1eb13e27e30d99e7da4999218c832c4e08 (main)。
文書の役割: 本書が全体計画（長期計画）の正本。短期計画は根部屋の [ORDER.md](../ORDER.md)、実行Workと受入条件は [MILESTONES.md](MILESTONES.md)、次アクションは [GOAL.md](GOAL.md)。

## 目的と変更してはいけない条件

- 目的: PURPOSE.md — 組織全体の開発効率と品質を上げる「AIネイティブなGitHub Actions」と標準化ツールのハブ。Self-hosted runner 上の Claude Code CLI による文脈理解つき自動化。
- 最終的な成果と判定範囲: 組織内複数リポジトリでの採用、AI提案への修正率 (Acceptance Rate) の継続的改善、雑務のAI化による人間の設計・意思決定時間の増加。
- 保護制約・資源・権限: SYSTEM_CONSTITUTION.md（Composite Action のみ・単一責任・@main 不使用・Secret は呼び出し元渡し等）、LOOP.md（1 run 1 改善・push/merge/対外送信禁止）。
- 他担当/外部システムとの責務境界: Workflow テンプレートは github-actions-templates、Runner 管理と利用ドキュメントは github-actions-hub の責務（SYSTEM_CONSTITUTION.md「役割分担」）。本リポは Action 実装・Action 単位テスト・バージョン管理のみ。

## 事業ゴールと計画IDの対応

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|PLAN-GAA-STABILIZE-001|none（Task Packet に事業参照の提供なし）|none|none|none|tests/・scripts/（テストスイート全グリーン化）|[M1: テストスイート全グリーン化](MILESTONES.md)|

事業参照は Task Packet で提供されていないため `none` とし、リポの既存目的（PURPOSE.md Phase 3: Stabilization & Adoption）に接続する。事業ゴールの創作は行わない。
Plan ID はリポ内で一意に発行し、文言・commit・再試行で変更しない。計画キーは `repository ID + Plan ID`（未提供の事業IDはキーに入れない）。
当該計画を再評価する条件: 上流の目的・制約変更（PURPOSE/SYSTEM_CONSTITUTION 改訂）、M1 の受入完了または失敗、計画スコープ (tests/, scripts/) 内の新証拠が前提を崩す場合、共通契約変更、リンク欠落・重複の検出時。計画キーと受入証拠が有効でスコープ内に差分がなければ全体を再分析しない。

## 全体構造と現在地

|実際の経路/責務|コード・契約|実装/受入/運転の状態|証拠と観測日|残る原因|
|---|---|---|---|---|
|AIレビュー・自動マージ|actions/review-and-merge/, .github/workflows/review-auto-merge.yml|運転確認済み（Phase 1-2 完了）|PURPOSE.md Current Status 2026-01-17|カスタムルール拡張は継続課題|
|コード生成・リファクタ・ドキュメント・リリースノート|actions/spec-to-code/, auto-refactor/, auto-document/, release-notes-ai/|実装済み・検証ワークフローと導入ガイドあり|examples/, instructions/ @ 01227b1|組織内導入・フィードバック収集が未完了（Phase 3）|
|一括操作・ワークフロー補助|actions/bulk-merge-prs/, bulk-rebase-prs/, pr-review-enqueuer/, publish-pr/, auto-merge/, auto-rebase/, action-fixer/|実装済み|instructions/ @ 01227b1|同上|
|品質計測|scripts/calculate_acceptance_rate.py, metrics/review_metrics.json, scripts/generate_review_quality_dashboard.py|限定受入済み（テストの一部が赤・収集エラー1件）|2026-12-20T15:11Z 観測: `python3 -m pytest -q -o addopts=""` 4 failed / 463 passed / 2 skipped、tests/scripts/test_generate_review_quality_dashboard.py 収集エラー（scripts がパッケージ化されていない）|日付固定フィクスチャの陳腐化、scripts/__init__.py 欠落|
|計画の標準入口|docs/GOAL_LONG_TERM.md, ORDER.md, docs/GOAL.md, docs/MILESTONES.md, docs/DOT.md|本計画で整備（2026-12-21）|本書|なし|

## 以前の計画から変える判断

|以前の前提・順序|最新の事実|維持/変更/後回し/終了|理由・影響先|
|---|---|---|---|
|（初回整備。旧ORDER/ROADMAP/GOAL_PLANは不在）|2026-12-20 の TAS 実行で pytest 4 失敗が再観測され、標準入口ファイル群も未着地|維持（新規整備）|LOOP.md の候補順序 1（pytest の失敗を最優先）に従い、テスト安定化を現在の実行波とする。影響先: ORDER.md, MILESTONES.md|

## 到達状態から逆算した段階

|段階|利用者が得る成果|必要な証拠|未達原因・依存|次の実行波に進む条件|
|---|---|---|---|---|
|1. Action ハブの提供（済）|12種のAI Actionsが利用可能|README/, instructions/, examples/ @ 01227b1|—|—|
|2. テスト基盤の安定化（現在）|main でテストスイートが全グリーンで、品質計測の変更を安全に検証できる|`python3 -m pytest -q` が失敗0・収集エラー0|日付依存フィクスチャ4件・収集エラー1件|[MILESTONES.md](MILESTONES.md) の Work 完了|
|3. 導入とフィードバック収集|組織内プロジェクトでの採用とフィードバックによる改善サイクル|ADOPTION_GUIDE.md に基づく採用手順の実地検証|外部リポジトリ側の導入判断|段階2完了後、採用候補との調整|

現在の実行波は [MILESTONES.md](MILESTONES.md) に約30分単位で定義する。遠い段階の実装詳細は、入力・必要性が確定した時に分割する。目的・保護条件以外の計画を変えるときは理由、影響する依存、再検証範囲を残す。
