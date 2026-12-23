# GOAL.md — github-actions-actions ゴール入口

## 正本への参照

- 全体計画: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)
- 短期計画: [ORDER.md](../ORDER.md)
- 判定基準: [.concept/charter.yml](../.concept/charter.yml)・[pytest.ini](../pytest.ini)
- 状態・マイルストーン: [MILESTONES.md](MILESTONES.md)
- 機械投影: [REPO_METADATA.json](../REPO_METADATA.json)

## Active Goal

`pytest -q` を緑に戻す。完了条件: 対象コミットで `pytest -q` が exit 0（失敗 0 件）。

## Next Action

Milestone Work: [MS-001-fix-failing-tests](MILESTONES.md#work-ms-001-fix-failing-tests)

## 再開条件

現在外部依存による待機はない。MS-001-fix-failing-tests 完了後は [ORDER.md](../ORDER.md)
の優先順と到達条件に従い、LOOP.md の順位で次の実行可能な候補を選ぶ。
