# GOAL_LONG_TERM.md — github-actions-actions 長期計画

正本の使命は [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) と [PURPOSE.md](../PURPOSE.md)。短期の優先順位は [ORDER.md](../ORDER.md)、Work と受入条件は [MILESTONES.md](MILESTONES.md)、現在の一手は [GOAL.md](GOAL.md) が正本。

## 使命

組織全体の GitHub Actions ワークフローで使う**共通 Composite Actions** の信頼できる唯一のソースを提供する。Self-hosted runner 上の Claude Code CLI を活用し、文脈を理解した自動化（レビュー、修正、ドキュメント生成）を実現する。

## 持続する成果

1. **安定した Action カタログ**。`actions/` 配下の全 Composite Action が構造標準（`action.yml`・`examples/`・`instructions/`）を満たし、`pytest -q` と Dry Run CI が緑のまま維持される。
2. **組織内採用とフィードバック**。PURPOSE の Phase 3「組織内プロジェクトへの導入とフィードバック収集」に対応し、`scripts/scan_adoption.py` と `metrics/` が現行リビジョンで採用状況と Acceptance Rate の証拠を生成する。
3. **自己文書化された運用**。AGENTS・LOOP・DOT・ORDER・MILESTONES が実態と一致し、worker が入口から現在の一手まで追える。

## 依存関係

- `github-actions-hub` が Action の設計方針と利用参照、Runner 管理を担う。`github-actions-templates` が Workflow レベルのテンプレートを担う。本リポは Composite Action の実装・テスト・バージョン管理のみを所有する（憲法「役割分担」）。
- 検証入口は `pytest -q`（pytest.ini / pyproject.toml 管理）と `.github/workflows/test-all-actions.yml` の Dry Run。self-hosted runner 上の Claude Code CLI 実行は実 runner 環境に依存する。

## 証拠

- 計画基準: 2026-12-24 / `9176554211164d78963cfc8e41296106c9265742`。
- 計画開始時の観測: `pytest -q` は 4 failed / 496 passed / 2 skipped（失敗は `tests/test_calculate_acceptance_rate.py` と `tests/test_generate_telemetry_report.py` の時刻・データ依存系）。採用・受入メトリクスは `metrics/` に生成物があるが、現行リビジョンでの再生成証拠は未確認。

## 見直し基準

- 全 Work の Acceptance が証拠付きで確認された後、Phase 3 の出口（組織内複数リポジトリでの採用と Acceptance Rate の継続向上）を再評価する。
- 新しい Action の追加・破壊的変更・目的の変更があったとき、本計画と ORDER/MILESTONES を同じ変更で更新する。
