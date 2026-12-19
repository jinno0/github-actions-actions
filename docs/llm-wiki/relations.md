# Repository relations
Repository: github-actions-actions

## tas-repository-standard
- Status: confirmed
- Relationship: consumer/provider-of-standard — 本リポジトリは共有リポジトリ標準（docs/DOT.md・GOAL/MILESTONES・commit guard）の適用対象であり、`tools/commit_guard.py` はピンされた bundle のコピー（Git blob `10d29132eb6908288e4668dd0671982319537e61`）。
- Responsibility: 本リポジトリは適用済みファイルの維持を 所有し、標準側（tas-repository-standard）が正本と `repository-standard-maintenance` スキルを所有する。
- Canonical sources: tas-repository-standard `registry/standards.yaml`、`skills/repository-standard-maintenance`
- Change rule: 標準側の bundle 改訂時に rollout が再実行され `tools/commit_guard.py` と baseline rule IDs が更新される。標準の変更は本リポ内で直接編集しない。
- Evidence: github-actions-actions:AGENTS.md sha256:ab2017b3412b77020e9ead042df87911de0752fb8eae1b8c6f119137ac0aad8d
- Evidence: github-actions-actions:tools/commit_guard.py sha256:65893e41d302fa22474e89c73ba46f70d85fb639e8d66e9c9f35f8bf63219b08
- Observation: AGENTS.md の「共通運用の仕組みへの接続」が standards.yaml と maintenance スキルへ接続している（check_agents_wiring.py exit 0, 2026-12-14）。
- Follow-up: [ ] tas-repository-standard 側の正本 checksum は本次実行では参照不可（共有 checkout へのアクセス禁止）のため未記録。次回の正当な read scope で `registry/standards.yaml` の sha256 を追記する。
