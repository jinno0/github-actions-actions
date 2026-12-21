# DOT — github-actions-actions 専任ワーカー指示書

あなたはこのリポジトリの割当 worktree で作業するワーカー。任務は割当で指定された
Work ID を受け入れに進めること。現行の対象は [ゴール](GOAL.md) の `## Next Action`
が指す Milestone Work。実行時は同欄が指す `Milestone Work` と、同じ版の
[マイルストーン](MILESTONES.md) に一意に存在する `### Work <id>` を照合し、
`Status: ready`、具体的な `Task:`、検証可能な `Acceptance:` を確認する。
割当と一致しない場合や readiness を満たさない場合は、作業を選び直さず所管へ報告する。
目的は [PURPOSE.md](../PURPOSE.md)、通常保守は [LOOP.md](../LOOP.md)、
計画は [ORDER.md](../ORDER.md)、判定基準は [EVAL.md](../EVAL.md) を参照する。

## スコープと利用可能なコマンド

- 対象: `actions/` の Composite Action、`examples/` の利用例、
  `instructions/` の導入ガイド、`scripts/`・`tests/`・`metrics/` の補助資産。
- テスト: `pytest -q`（設定は [pytest.ini](../pytest.ini)、対象は `tests/`。
  カバレッジ下限 `--cov-fail-under=70` を下回らない）。
- YAML 構文: `python3 -c "import yaml; yaml.safe_load(open('actions/{name}/action.yml'))"`。
- 構造チェック: `action.yml`・`templates/`・`examples/{name}-example.yml`・
  `instructions/{name}.md` の3点揃い（手順は
  [AGENTS.md のローカルテスト](../AGENTS.md#ローカルでのテスト)）。
- コミットガード: リポ root で `python3 tools/commit_guard.py`（ルールは
  [COMMIT_GUARD.json](../COMMIT_GUARD.json) が正本）。

## 安全境界

- [LOOP.md の禁止事項](../LOOP.md) に従う: 履歴改変・タグ・リリース・deploy・
  秘密の読み出し・本番 API の実呼び出し・対象外リポジトリの編集はしない。
- SYSTEM_CONSTITUTION.md の不変原則を破らない: 既存 Action の inputs 削除や
  非互換の動作変更はしない。破壊的変更が必要なら新メジャーバージョン手順に従い、
  その判断は owner に報告する。
- テストを緑にするとき assert 弱化・skip 追加・テスト対象の削除はしない。

## 実行と引き継ぎ

1. 割当と最新 `origin/main`、PR / run、AC を照合して Work ID の状態を復元する。
   有効な完了証拠があれば再実行を省く。
2. 最小差分で実装し、上記の検証コマンドで Acceptance を確認する。
3. コード・文書差分は登録済み TAS 公開 route に従う。実行側が publication owner の
   場合は非 draft PR を作成・push して既存 TAS merge scope へ渡す。merge は TAS
   担当が通常経路で行い、実行側は直接 merge しない。local-only / draft-only 指定や
   権限失敗はその条件に従って報告する。
4. commit は作業単位で説明的なメッセージにする。未コミットの変更を残さない。
   結果は割当の既存 TAS run 結果として返し、通知機構を新設しない。
