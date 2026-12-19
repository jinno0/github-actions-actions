# Repository relations
Repository: github-actions-actions

## tas-repository-standard
- Status: confirmed
- Relationship: consumer — 本リポは共通リポ運用標準（commit guard・入口構成・GOAL/MILESTONES provisioning）の適用対象
- Responsibility: 本リポは登録済み TAS 対象として docs/DOT.md・docs/GOAL.md・docs/MILESTONES.md・tools/commit_guard.py・COMMIT_GUARD.json を維持する。標準側の正本と runner は tas-repository-standard が保守する。
- Canonical sources: tas-repository-standard:registry/standards.yaml, tas-repository-standard:skills/repository-standard-maintenance/SKILL.md, github-actions-actions:AGENTS.md
- Change rule: 共通標準の revision 変更時に同じ rollout skill（repository-standard-maintenance）で再適用する。AGENTS.md の接続は pinned snapshot の tools/check_agents_wiring.py で検証する（checker は対象リポへコピーしない）。
- Evidence: github-actions-actions:tools/commit_guard.py sha256:65893e41d302fa22474e89c73ba46f70d85fb639e8d66e9c9f35f8bf63219b08
- Evidence: github-actions-actions:COMMIT_GUARD.json sha256:1cec5cdfd129803b67e5e68cdadb16680c859c15e2735f8e5a0931d8b026da23
- Follow-up: [ ] tas-repository-standard: rollout 再適用トリガの観測（GOAL/MILESTONES/DOT・COMMIT_GUARD.json/tools/commit_guard.py の変更・欠落を TAS polling が検知したら同一 bounded rollout を再実行する）
