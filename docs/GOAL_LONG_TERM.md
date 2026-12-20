# GOAL_LONG_TERM - github-actions-actions 長期計画

正本: このファイル。短期の優先順位・制約はルート [ORDER.md](../ORDER.md)。現行の実行ポインタは [GOAL.md](GOAL.md)、成果と受入条件は [MILESTONES.md](MILESTONES.md)。

## 大目標（PURPOSE.md から）

組織全体の開発効率と品質を上げる「AIネイティブな GitHub Actions（Composite Actions）」の信頼できる唯一のソースを提供する。Self-hosted runner 上の Claude Code CLI による文脈理解型自動化（レビュー・修正・ドキュメント生成）を中核とする。

## 到達したい成果と依存

1. **品質計測の信頼性**（前提）: metrics 生成スクリプト群とそのテストが green であること。現在 4 件のテスト失敗 + 1 件の collection error が未解決（[MILESTONES.md](MILESTONES.md) の Work pytest-restore-green）。
2. **安定性の証明**: 各 Action（review-and-merge, spec-to-code, action-fixer, auto-refactor, auto-document, release-notes-ai ほか）が examples/ の検証ワークフローで安定動作すること。
3. **組織内導入**: 複数リポジトリでの採用とフィードバック収集（ADOPTION.md, ADOPTION_GUIDE.md, metrics/acceptance-rate-baseline-2026-02-07.md が観測の正本）。
4. **Acceptance Rate の継続改善**: AI 提案の修正率を計測し続け、向上させること。

依存関係: 1 → (2, 3) → 4。計測が壊れたままでは 3/4 の判断材料がないため 1 を最優先とする。

## 改訂基準

- 新しい Action の追加・既存 Action の破壊的変更（SYSTEM_CONSTITUTION.md の進化ルール参照）が起きたとき、該当成果行を更新する。
- 導入リポジトリ数・Acceptance Rate に変化があったとき、証拠（metrics/ 配下）とともに記録する。
- Phase 3 完了の判定は「導入済みリポジトリからのフィードバックが継続的に観測できること」とする。

## 現在位置（2026-12-21 時点）

- Phase 1, 2 は完了（PURPOSE.md 記載の検証済み成果）。
- Phase 3 は進行中。最初の障害はテスト失敗4件（品質計測系）。次手は [GOAL.md](GOAL.md) を参照。
