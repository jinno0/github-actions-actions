# Repository relations
Repository: github-actions-actions

## tas-repository-standard
- Status: confirmed
- Relationship: consumer/provider-of-standard — 本リポジトリは共有リポジトリ標準（docs/DOT.md・GOAL/MILESTONES・commit guard）の適用対象であり、`tools/commit_guard.py` はピンされた bundle のコピー（Git blob `92650575ddfe27f6ba8f347238dc7aa14336abd2`）。
- Responsibility: 本リポジトリは適用済みファイルの維持を所有し、標準側（tas-repository-standard）が正本と `repository-standard-maintenance` スキルを所有する。
- Canonical sources: tas-repository-standard `registry/standards.yaml`、`skills/repository-standard-maintenance`
- Change rule: 標準側の bundle 改訂時に rollout が再実行され `tools/commit_guard.py` と baseline rule IDs が更新される。標準の変更は本リポ内で直接編集しない。
- Evidence: github-actions-actions:AGENTS.md sha256:ab2017b3412b77020e9ead042df87911de0752fb8eae1b8c6f119137ac0aad8d
- Evidence: github-actions-actions:tools/commit_guard.py sha256:fc618c536f5b7f0e3e7f6554ae750d89fdc0d22dcd18e27ff823d35bca5e19b3
- Evidence: github-actions-actions:COMMIT_GUARD.json sha256:1cec5cdfd129803b67e5e68cdadb16680c859c15e2735f8e5a0931d8b026da23
- Observation: AGENTS.md の「共通運用の仕組みへの接続」が standards.yaml と maintenance スキルへ接続している（check_agents_wiring.py exit 0, 2026-12-15）。
- Follow-up: [ ] tas-repository-standard 側の正本 checksum は本実行では参照不可（共有 checkout へのアクセス禁止）のため未記録。次回の正当な read scope で `registry/standards.yaml` の sha256 を追記する。
