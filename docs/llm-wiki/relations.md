# Repository relations
Repository: github-actions-actions

## ai-hub
- Status: confirmed
- Relationship: operator/operated — ai-hub が本リポの care mission・自律 run の実行器として worktree を割り当て、concept-sync 系のランタイム状態（`.concept/`・`.audit/`）を本リポへ残す。
- Responsibility: 本リポは Actions・テスト・計画文書を所有する。ai-hub は dispatch・実行・観測の harness を所有し、本リポの目的・権限を変更しない。
- Canonical sources: ai-hub:AGENTS.md、github-actions-actions:.concept/
- Change rule: ai-hub 側の worktree 規約・runtime 状態形式が変わったら `.concept/`・`.audit/` の追跡内容と本メモを照合する。
- Evidence: github-actions-actions:.concept/run_state.json sha256:f71e1513651e6baf5a5794668c7d1ca7da895415400f4c785d60f1f88527955b
- Evidence: ai-hub:runs/20261211-073817-554637/prompt.md sha256:dc34a224c95573fba76db95e6a6f1223e098bd55194c0d35517af8c22ecccbb5
- Observation: `.concept/run_state.json` は run_index を持つ harness 状態であり、本 run（OI-20261211-160）の prompt が care mission の配送を示す。`tas_autopilot:configs/fleet_assignments.toml` には本リポ名の登録が確認できなかった（2026-12-11 grep）。
- Follow-up: [ ] tas_autopilot 側で本リポの登録経路（fleet_assignments 以外）を確認し、判明したら関係を confirmed へ更新する。
