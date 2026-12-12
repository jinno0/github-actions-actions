# GOAL

Updated: 2026-12-11

## 正本への参照

- [大目標・非目標・成功条件](../PURPOSE.md)
- [変更不可の絶対ルール](../SYSTEM_CONSTITUTION.md)
- [実行単位と受け入れ条件](MILESTONES.md)
- [自律改善 run の規則](../LOOP.md)
- [Action 構造標準・検証手順](../AGENTS.md)

## Active Goal

PURPOSE.md Phase 3「Stabilization & Adoption」を進める。公開済みの各 Action が
組織内プロジェクトへ導入できる品質（構造標準・文書・検証の一貫性）を保つことを
確認し、根拠のある不一致を最小差分で直す。

## Acceptance

- 各 Action が AGENTS.md の構造標準（action.yml / templates / examples / instructions）と
  `.github/workflows/test-all-actions.yml` の判定に沿った状態である。
- `python3 -m pytest -q` が合格する。
- 文書と実装・CI の不一致は、どちらを正本とするかの根拠とともに正本側を修正する。

## Next Action

Milestone Work: [P3-001-templates-consistency](MILESTONES.md#work-p3-001-templates-consistency)
