# DOT.md — github-actions-actions ワーカー標準指示

このファイルは TAS 標準の worker guidance 正本。対象 repo は `jinno0/github-actions-actions`。
ここから目的を探し直さない。現行の作業は [GOAL.md](GOAL.md) の `## Next Action` が指す
[MILESTONES.md](MILESTONES.md) の `### Work <ID>` 1件だけ。

## エントリポイントと正本

| 役割 | 正本 |
| --- | --- |
| AI作業の入口・運用規約 | [AGENTS.md](../AGENTS.md) |
| 目的・非目標・成功条件 | [PURPOSE.md](../PURPOSE.md) |
| 現行ゴールと次の1件 | [GOAL.md](GOAL.md) → [MILESTONES.md](MILESTONES.md) |
| 継続作業の規約（1 run = 1 改善） | [LOOP.md](../LOOP.md) |
| 絶対ルール | [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) |
| Action 一覧 | [ACTIONS.md](../ACTIONS.md)、[README.md](../README.md) |
| テスト方針 | [TESTING.md](../TESTING.md) |
| 環境マーカー | [REPO_ENVIRONMENT.json](../REPO_ENVIRONMENT.json) |

TAS 管理ファイルの共通構成と skill 呼出契約は
[標準catalog](https://github.com/jinno0/tas-repository-standard/blob/main/registry/standards.yaml) と
[repository-standard-maintenance skill](https://github.com/jinno0/tas-repository-standard/blob/main/skills/repository-standard-maintenance/SKILL.md)
が所有する。共有規則をここへ複製しない。

## 作業の決め方

1. `docs/GOAL.md` の `## Next Action` にある `Milestone Work:` リンクを1件だけ読む。リンク先以外の Work を実行しない。
2. `### Work <ID>` の `Task:` と `Acceptance:` を固定条件にする。Work ID は再試行・継続 TASK でも変えない。
3. `Status: ready` が1件も無い、またはリンクが一意な Work に解決しないときは作業を始めず、GOAL/MILESTONES の不整合として報告する。

## 検証

- 受入条件に効く最小の検査を選ぶ。Action の構造検証は [TESTING.md](../TESTING.md) の方針（structural/smoke）に従う。
- YAML 構文: `python3 -c "import yaml; yaml.safe_load(open('<file>'))"`。全 action の一括確認は [AGENTS.md](../AGENTS.md)「ローカルでのテスト」の手順。
- Python テストは `python3 -m pytest -q`（[LOOP.md](../LOOP.md) の既定。pytest.ini で coverage >= 70% を要求）。
- docs/判定成果物だけの変更では製品 suite を再実行しない。引用したパス・キーの実在確認を証拠にする。
- 未計測・未確認を 0 や成功へ補完しない。

## 安全境界

- 変更範囲は採用済み Task Packet の範囲内。[SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) と [LOOP.md](../LOOP.md)「禁止事項」を破らない。
- commit は変更ファイルを明示指定した説明的な Conventional Commit 1件。履歴書き換え（rebase / force-push）をしない。
- push・PR 作成・merge・deploy・外部送信の可否は run の Task Packet と AGENTS.md の規定に従う。merge は TAS の着地担当が行い、worker は直接 merge しない。
- 秘密（`.env`・トークン・認証情報）の読み出し・コミット・本番 API の実呼び出しは禁止。実在顧客情報をリポジトリへ格納しない。
- commit guard: [COMMIT_GUARD.json](../COMMIT_GUARD.json) の宣言的ルールを `python3 tools/commit_guard.py` が検査する（索引に対する静的検査のみ。shell command は実行しない）。

## 報告

- 成果・検証（command と exit）・未達・残る障害を最終出力に書く。CI の未登録・待機・失敗は成果受入の成功として扱わない。
- 安全な改善が無い・検証が通らない・時間切れのときは [LOOP.md](../LOOP.md)「中断レポート」に従って変更を残さず終わる。
