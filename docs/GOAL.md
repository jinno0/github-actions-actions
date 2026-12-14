# GOAL — github-actions-actions

このリポジトリの現在の実行目標。長期の目的は [PURPOSE.md](../PURPOSE.md)、
絶対規則は [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) を正本とする。

## 現在の状態

Phase 3（Stabilization & Adoption）: 各 Action の検証ワークフロー・導入ガイドは整備済み。
テストスイートは `tests/test_generate_telemetry_report.py` に4件の実失敗がある
（観測: 2026-12-14, `python3 -m pytest -q -o addopts=""` で 4 failed / 496 passed）。
失敗はいずれも期間フィルタのテストが「今日」を `2026-02-04` とハードコードしている
時間依存（time-bomb）テストが原因。

## Next Action

Milestone Work: [TELEMETRY-PERIOD-TESTS](MILESTONES.md#work-telemetry-period-tests)

## 参照

- [MILESTONES.md](MILESTONES.md) — マイルストーンと Work の正本
- [DOT.md](DOT.md) — worker 向け作業手順
- [../LOOP.md](../LOOP.md) — 自律改善ループ（bounded task）
