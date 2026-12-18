# DOT.md — github-actions-actions ワーカー標準指示

このファイルは TAS 標準の worker guidance 正本。対象repoは `jinno0/github-actions-actions`。
ここから目的を探し直さない。現行の作業は [GOAL.md](GOAL.md) の `## Next Action` が指す
[MILESTONES.md](MILESTONES.md) の `### Work <ID>` 1件だけ。

## エントリポイントと正本

| 役割 | 正本 |
| --- | --- |
| AI作業の入口 | [AGENTS.md](../AGENTS.md) |
| 目的・非目標 | [PURPOSE.md](../PURPOSE.md) と [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) |
| 現行ゴールと次の1件 | [GOAL.md](GOAL.md) → [MILESTONES.md](MILESTONES.md) |
| 継続作業（候補順位・手順・禁止事項） | [LOOP.md](../LOOP.md) |
| Action 一覧と使い方 | [README.md](../README.md) |
| Action 開発ノウハウ・Dry Run 検証 | [AGENTS.md](../AGENTS.md)「GitHub Actions 開発ノウハウ」 |

TAS管理ファイルの共通構成と skill 呼出契約は [標準catalog](https://github.com/jinno0/tas-repository-standard/blob/main/registry/standards.yaml) と
[repository-standard-maintenance skill](https://github.com/jinno0/tas-repository-standard/blob/main/skills/repository-standard-maintenance/SKILL.md) が所有する。共有規則をここへ複製しない。

## 作業の決め方

1. `docs/GOAL.md` の `## Next Action` にある `Milestone Work:` リンクを1件だけ読む。リンク先以外の Work を実行しない。
2. `### Work <ID>` の `Task:` と `Acceptance:` を固定条件にする。Work ID は再試行・継続TASKでも変えない。
3. `Status: ready` が1件も無い、または `Active Goal: none` のときは未選択の Work を実行しない。
4. GOAL/MILESTONES の更新が委任された範囲では、[LOOP.md](../LOOP.md) の候補順位（pytest 失敗 → TODO/FIXME → README/docs と実装の不一致）で次の1件だけを決める。1 run = 1 改善。

## 検証

- 受入条件に効く最小の検査を選ぶ。既定のテストコマンドは `pytest -q`（pytest.ini が tests/ 配下と coverage を構成）。絞り込みには `pytest -q --no-cov <対象>` を使う。
- action.yml の YAML 構文は `python3 -c "import yaml; yaml.safe_load(open('...'))"` で確認する（[AGENTS.md](../AGENTS.md) の Dry Run 検証）。
- 文書だけの変更では製品 suite を再実行しない。引用した `path:line` の実在確認を証拠にする。
- 未計測・未確認を成功に補完しない。失敗した検査は同じ条件で変更前の版と切り分ける。

## 安全境界

- 禁止事項は [LOOP.md](../LOOP.md)「禁止事項」が正本: push・force-push・履歴改変・deploy・秘密の読み出し/コミット・対象外リポジトリ編集は run 失敗。
- テンプレートのプレースホルダーは `{VARIABLE_NAME}` 形式、action.yml 内で heredoc を使わない（AGENTS.md ノウハウ）。
- commit は変更ファイルを明示指定した説明的な Conventional Commit 1件。merge と公開は TAS の着地担当・dispatch 経路に従う。
- 実在顧客情報をリポジトリへ格納しない。
- commit guard: [COMMIT_GUARD.json](../COMMIT_GUARD.json) の宣言的ルールを `python3 tools/commit_guard.py` が Git index に対して静的に検査する（shell command は実行しない）。

## 報告

- 変更ファイル・検証（command と exit）・未達・残課題を最終出力に書く（[LOOP.md](../LOOP.md) 手順5）。
- blocked のときは blocker と再開条件を MILESTONES 側に記録し、待機を完了へ混ぜない。
