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
- Observation: tools/commit_guard.py は固定 bundle（source commit b318354b、tree 1ded4711）の Git blob 10d29132 と一致。COMMIT_GUARD.json は bundle の baseline（blob 5351ac00）と一致。commit-msg hook は repo の common hooks dir に導入済みで、外部 core.hooksPath（~/.config/git/hooks）の delegate 経由で発火する。
- Follow-up: [ ] tas-repository-standard: rollout 再適用トリガの観測（GOAL/MILESTONES/DOT・COMMIT_GUARD.json/tools/commit_guard.py の変更・欠落を TAS polling が検知したら同一 bounded rollout を再実行する）

## ai-hub
- Status: confirmed
- Relationship: operator/operated — ai-hub が本リポの care mission・自律 run の実行器として worktree を割り当て、concept-sync 系のランタイム状態（`.concept/`・`.audit/`）を本リポへ残す。
- Responsibility: 本リポは Actions・テスト・計画文書を所有する。ai-hub は dispatch・実行・観測の harness を所有し、本リポの目的・権限を変更しない。
- Canonical sources: ai-hub:AGENTS.md、github-actions-actions:.concept/
- Change rule: ai-hub 側の worktree 規約・runtime 状態形式が変わったら `.concept/`・`.audit/` の追跡内容と本メモを照合する。
- Evidence: github-actions-actions:.concept/run_state.json sha256:f71e1513651e6baf5a5794668c7d1ca7da895415400f4c785d60f1f88527955b
- Evidence: ai-hub:runs/20261214-082116-300166/prompt.md sha256:be6e7e68ab1233ed5d23cddef8c69525f53be3cf2b7fcb0ba27e7cef95e15e1b
- Observation: `.concept/run_state.json` は run_index を持つ harness 状態であり、本 run（OI-20261214-289）の prompt が care mission（skill repository-standard-rollout の適用）の配送を示す。`tas_autopilot:configs/fleet_assignments.toml` には本リポ名の登録がなく、`configs/repo_clone_remotes.toml`（clone 経路の名前解決）にのみ同名が出る（OI-20261214-287 時点の照合）。
- Follow-up: [ ] tas_autopilot 側で本リポの登録経路（fleet_assignments 以外）を確認し、判明したら関係を confirmed へ更新する。
