# GOAL — github-actions-actions

現在の目標と次の一手。大目標は [PURPOSE.md](../PURPOSE.md)、絶対ルールは [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)、
マイルストーンと受入状況は [MILESTONES.md](MILESTONES.md)、作業手順は [DOT.md](DOT.md) を参照。

## Active Goal: 検証スイートの復旧（uv build とテスト収集）

リポジトリの Python プロジェクトが `uv sync` で setuptools の flat-layout discovery error によりビルド不能
（2026-12-14 観測: `error: Multiple top-level packages discovered in a flat-layout: ['metrics', 'actions', 'instructions']`）。
さらに `tests/scripts/` に `__init__.py` がなく、`tests/scripts/test_generate_review_quality_dashboard.py` の
`scripts.*` import が collection error になる環境がある。MS-001 の受入条件（pytest 全テスト PASS）を
維持できる状態へ戻す。

## Next Action

Milestone Work: [restore-verification-suite](MILESTONES.md#work-restore-verification-suite)
