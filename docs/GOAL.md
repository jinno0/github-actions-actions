# GOAL — github-actions-actions

このリポジトリの現在の実行目標。長期の目的は [PURPOSE.md](../PURPOSE.md)、
絶対規則は [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) を正本とする。

## 現在の状態

Phase 3（Stabilization & Adoption）: 各 Action の検証ワークフロー・導入ガイドは整備済み。
テストスイートに日付依存の実失敗が4件ある（観測: 2026-12-15、
`pytest -q -o addopts=""` で 4 failed / 496 passed / 2 skipped）。
失敗はいずれも fixture の timestamp が固定日付（2026-02-03 等）で、
スクリプトのデフォルト期間フィルタ（直近7日）の範囲外に落ちることが原因。

## Next Action

Milestone Work: [DATE-DEPENDENT-TESTS](MILESTONES.md#work-date-dependent-tests)

## 参照

- [MILESTONES.md](MILESTONES.md) — マイルストーンと Work の正本
- [DOT.md](DOT.md) — worker 向け作業手順
- [../LOOP.md](../LOOP.md) — 自律改善ループ（bounded task）
