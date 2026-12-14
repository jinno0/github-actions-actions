# DOT.md — github-actions-actions 作業手順（worker guidance）

作業する AI worker が最初に開く手順書。目的は [PURPOSE.md](../PURPOSE.md)、絶対ルールは
[SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)、継続改善ループは [LOOP.md](../LOOP.md)、
現在の目標と次の作業は [GOAL.md](GOAL.md) と [MILESTONES.md](MILESTONES.md)。

## このリポジトリの守備範囲

- Composite Actions（`actions/*/action.yml`）とその `templates/`・`examples/`・`instructions/` の保守。
- メトリクス収集・集計スクリプト（`scripts/`）とテスト（`tests/`）。
- 管轄外: workflow テンプレート（github-actions-templates）・runner 管理（github-actions-hub）・
  アプリ固有 CI/CD。SYSTEM_CONSTITUTION.md の非目標を参照。

## 作業の入口

1. [GOAL.md](GOAL.md) の `## Next Action` リンク先 Work（[MILESTONES.md](MILESTONES.md)）を確認し、
   その Task と Acceptance に従う。
2. 実行可能な Work が無いときは [LOOP.md](../LOOP.md) の候補順
   （`python3 -m pytest -q` の失敗 → ソース内 TODO/FIXME → README/docs と実装の不一致）で 1 件を選ぶ。
3. Action の新規作成・大幅修正では `actions/{name}/`・`examples/{name}-example.yml`・
   `instructions/{name}.md` の 3 点セットを同期する（[AGENTS.md](../AGENTS.md)「Action構造標準」）。

## 検証コマンド

- テスト: `python3 -m pytest -q`（失敗 1 件を直すのが最優先候補）。
- YAML 構文: `find actions -name 'action.yml' -exec python3 -c "import yaml; yaml.safe_load(open('{}'))" \;`
- Action 構造（example/instruction 対応）: `tests/integration/test_action_structure.py`。
- CI の dry run 検証は `.github/workflows/test-all-actions.yml` を参照。

## 安全境界

- [LOOP.md](../LOOP.md) の禁止事項に従う: push / force-push / 履歴改変 / deploy・リリース・対外送信の実行禁止。
- 秘密（`.env`・トークン・認証情報）の読み出し・コミット禁止。本番 API はモックで検証する。
- 既存テストを壊したまま commit しない。1 run は 1 改善。

## 引き継ぎ

- 成果は説明的な commit として残し、該当 Work の Evidence に検証結果を追記する。
- 共通リポ運用標準（commit guard・入口構成・GOAL/MILESTONES provisioning）の変更は
  tas-repository-standard の `repository-standard-maintenance` スキル経由で行う
  （[AGENTS.md](../AGENTS.md)「共有運用の仕組みへの接続」参照）。
