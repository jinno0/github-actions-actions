# DOT — worker 作業手順（github-actions-actions）

このリポジトリで作業する worker が最初に読む手順。目的は [../PURPOSE.md](../PURPOSE.md)、
絶対規則は [../SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)、
現在の実行目標は [GOAL.md](GOAL.md)、Work の正本は [MILESTONES.md](MILESTONES.md)。

## 対象範囲

- Composite Actions（`actions/*/action.yml` + `templates/`）、その利用例（`examples/`）・
  導入ガイド（`instructions/`）、メトリクス収集スクリプト（`scripts/`）とテスト（`tests/`）。
- 新規 Action 作成時は [../AGENTS.md](../AGENTS.md) の「Action構造標準」
  （action.yml / examples / instructions の3点セット）に従う。

## 作業手順

1. [GOAL.md](GOAL.md) の `## Next Action` リンク先の Work（[MILESTONES.md](MILESTONES.md)）を確認する。
2. Work の `Task:` に沿って最小差分で実装する。1作业 = 1改善（[../LOOP.md](../LOOP.md)）。
3. 以下の検証を実施する。

## 検証コマンド

```bash
# テストスイート（pytest.ini の addopts は pytest-cov を要求するため、
# pytest-cov 未導入環境では -o addopts="" を付ける。PYTHONPATH に
# ai-hub 等が混入している環境では env -u PYTHONPATH で実行する）
env -u PYTHONPATH python3 -m pytest -q -o addopts=""

# Action 構造チェック（AGENTS.md「Dry Run 検証」参照）
find actions -name 'action.yml' -exec python3 -c "import yaml; yaml.safe_load(open('{}'))" \;

# commit guard（commit-msg hook が同じ検査を実行する）
python3 tools/commit_guard.py
```

## 安全境界

- deploy・リリース・対外送信・タグ操作は禁止。push は PR 経由のみ。
- 秘密（トークン・`.env`）の読み出し・コミット禁止。外部 API はモックで検証。
- 既存 Action の `inputs` 削除・非互換変更は憲法違反（SYSTEM_CONSTITUTION.md）。
- このリポジトリは Runner 管理を行わない（`github-actions-hub` の責務）。

## 引き継ぎ

- 検証済み成果は Conventional Commits（例: `fix: telemetry: ...`）で commit し、
  通常の PR 経路で公開する。Work 完了時は MILESTONES.md の該当 Work の
  Status と証拠を同一 commit で更新する。
