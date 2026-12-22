# EVAL.md — github-actions-actions 評価指示

[計画](ORDER.md) と [マイルストーン](docs/MILESTONES.md) を開き、開始・再開時に
割当と候補 Git SHA を照合する。成果受入時は、対象 SHA、実行条件、コマンド、
終了コードと出力を既存の TAS run で確認する。既存の結果を使う場合は、その
結果の SHA と、候補との入力・実行条件の一致を記録する。異なる入力の結果は
候補に結び付けて取り直す。

| 成果 | 評価手順と期待値の出典 | 判定と次の判断 |
| --- | --- | --- |
| テストスイートの緑化 | 対象 SHA で `pytest -q` を実行する（設定は [pytest.ini](pytest.ini)、対象は [tests/](tests/)）。`--cov-fail-under=70` のカバレッジ下限も pytest.ini が正本。 | exit 0 なら合格。失敗があれば不合格とし、対象テスト・SHA・出力を残す。assert 弱化・skip 追加・テスト対象の削除で緑化した変更は受け入れない。実行環境が取れなければ未確認とし、取得条件を残す。 |
| Action 構造の3点揃い | `actions/{name}/` ごとに `action.yml`・`templates/`（プロンプトを使う Action のみ）・`examples/{name}-example.yml`・`instructions/{name}.md` を照合する（手順は [AGENTS.md のローカルテスト](AGENTS.md#ローカルでのテスト)）。YAML 構文は `python3 -c "import yaml; yaml.safe_load(open('actions/{name}/action.yml'))"` で確認する。 | 対象 Action の3点が揃い YAML が parse できれば合格。欠落があれば不合格とし、不足ファイルを [AGENTS.md の構造標準](AGENTS.md#action構造標準standard-action-structure) に従って補う。 |
| Dry Run CI | `.github/workflows/test-all-actions.yml` の対象ジョブが PR / push でパスする。 | CI がパスすれば合格。未登録・待機・失敗は合格にせず、失敗条件を修正に戻す。 |
| 計画原本と投影の整合性 | 原本を更新した変更では、[投影](REPO_METADATA.json) の出典パス・要約・短期状態と `git hash-object` の blob を原本と照合する。 | 出典と blob が一致すれば合格。不一致は同じ変更で修正し再確認する。 |
| コミットガード | `python3 tools/commit_guard.py` を staged index に対して実行する（ルールは [COMMIT_GUARD.json](COMMIT_GUARD.json) が正本）。 | exit 0 なら合格。欠落パスがあれば index へ追加して再確認する。 |

実測ゼロは対象を固定した観測が 0 を返したときに記録する。測定していない
場合や証拠が取れない場合は未確認とする。不合格は該当作業の修正へ戻し、
未確認は不足証拠と再確認の契機を残して独立した作業を進める。
