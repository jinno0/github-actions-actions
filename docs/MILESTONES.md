# MILESTONES — github-actions-actions

マイルストーンの正本は `.concept/charter.yml`。ここは現在の受入状況と TAS Work の入口。

## Milestone Status

- MS-001 MVP: 13種のAI Actions提供・検証完了 — done
- MS-002 Stabilization & Adoption — active
  - 受入率ベースライン文書は整備済み（`metrics/acceptance-rate-baseline-2026-02-07.md`）。
  - 実データは 0 件（レビュー件数 >= 20・受入率 >= 70% が受入条件）。実環境でのレビュー収集は外部依存。
- MS-003 Organization-wide Rollout — planned（MS-002 依存）

## Work Entries

### Work restore-verification-suite
Status: ready
Task: pyproject.toml に setuptools の package discovery を明示指定して `uv sync` を成功させる（2026-12-14 観測: Multiple top-level packages discovered in a flat-layout: ['metrics', 'actions', 'instructions']）。あわせて tests/scripts/__init__.py を追加し scripts.* import の collection error を防ぐ。
Acceptance: `uv sync` が exit 0 になり、`uv run pytest -q` が collection error 0・全テスト PASS すること。実行ログを下記 Evidence に追記する。

### Evidence: restore-verification-suite

- 2026-12-14 (TAS skill rollout run 20261214-010025-931396): `uv sync` が setuptools build editable で失敗
  （Multiple top-level packages discovered in a flat-layout: ['metrics', 'actions', 'instructions']）。
  同 run で `python3 -m pytest -q` が `tests/scripts/test_generate_review_quality_dashboard.py` の収集で
  `ModuleNotFoundError: No module named 'scripts.generate_review_quality_dashboard'` で中断することを確認。
