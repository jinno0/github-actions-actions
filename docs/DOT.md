# DOT.md — github-actions-actions ワーカー標準指示

このファイルは TAS 標準の worker guidance 正本。対象repoは `jinno0/github-actions-actions`。
ここから目的を探し直さない。現行の作業は [GOAL.md](GOAL.md) の `## Next Action` が指す
[MILESTONES.md](MILESTONES.md) の `### Work <ID>` 1件だけ。

## エントリポイントと正本

| 役割 | 正本 |
| --- | --- |
| AI作業の入口 | [AGENTS.md](../AGENTS.md) |
| 目的・非目標 | [PURPOSE.md](../PURPOSE.md)、ゴール/マイルストーンは [.concept/charter.yml](../.concept/charter.yml) |
| 現行ゴールと次の1件 | [GOAL.md](GOAL.md) → [MILESTONES.md](MILESTONES.md) |
| 継続作業の規則 | [LOOP.md](../LOOP.md) |
| Action構造標準・Dry Run検証 | [AGENTS.md](../AGENTS.md) |
| テスト方針 | [TESTING.md](../TESTING.md) |

TAS管理ファイルの共通構成と skill 呼出契約は [標準catalog](https://github.com/jinno0/tas-repository-standard/blob/main/registry/standards.yaml) と
[repository-standard-maintenance skill](https://github.com/jinno0/tas-repository-standard/blob/main/skills/repository-standard-maintenance/SKILL.md) が所有する。共有規則をここへ複製しない。

## 作業の決め方

1. `docs/GOAL.md` の `## Next Action` にある `Milestone Work:` リンクを1件だけ読む。リンク先以外のWorkを実行しない。
2. `### Work <ID>` の `Task:` と `Acceptance:` を固定条件にする。Work ID は再試行・継続TASKでも変えない。
3. 現行の `Status: ready` が1件も無い、または `Active Goal: none` のときは作業を始めず、GOAL/MILESTONES の不整合として報告する。
4. 製品成果が既存証拠から決まらない場合は、目的と公開状態を根拠に次の成果を定義する Work を作る。目的や結論を捏造しない。

## 検証

- 通常の検証は `pytest -q`（[pytest.ini](../pytest.ini): testpaths=tests、`--cov-fail-under=70`）。[LOOP.md](../LOOP.md) の検証コマンドも同じ。
- lint ゲートは `ruff check .`（charter の quality_gates: lint+test）。
- Action 変更時は [AGENTS.md](../AGENTS.md) の Dry Run 検証手順（YAML 構文チェックと構造チェック）を使う。CI 側の検証は `.github/workflows/test-all-actions.yml` が担う。
- docs/判定成果物だけの変更では製品suiteを再実行しない。
- 未計測・未確認を 0 や成功へ補完しない。

## 安全境界

- 変更範囲は採用済み Task Packet・既存委任の範囲内。憲法 [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) と owner decision の権限境界を変更しない。
- [LOOP.md](../LOOP.md) の禁止事項を守る（push・履歴改変・タグ/リリース・deploy・秘密の読出し・1 run で2件目の改善などは禁止）。
- commit は変更ファイルを明示指定した説明的な Conventional Commit 1件。`git add -A`、履歴書き換え（rebase / force-push）をしない。
- merge は TAS の着地担当が行う。他repoへ書き込まない。新しい cron・daemon・driver・台帳・通知経路を作らない。
- 実在顧客情報をリポジトリへ格納しない。
- commit guard: [COMMIT_GUARD.json](../COMMIT_GUARD.json) の宣言的ルールを `python3 tools/commit_guard.py` が検査する
  （索引に対する静的検査のみ。shell command は実行しない）。

## 報告

- 成果・検証（command と exit）・未達・残る障害を最終出力に書く。CI の未登録・待機・失敗は成果受入の成功として扱わない。
- blocked のときは blocker と resume condition を所有する計画へ記録し、Work を `blocked` にする。waiting を完了へ混ぜない。

## ハンドオフ

- Work を受入済みにしたら MILESTONES.md の当該 entry を `done` に更新し、実行可能な次の成果があれば GOAL.md の `## Next Action` を同じ変更で進める。
- 外部依存だけが残る場合は `Active Goal: none` とし、blocker と再開条件をこの MILESTONES.md に記録して REPO_METADATA.json の short_term を `blocked` にする。
