# GOAL

Updated: 2026-12-24

持続する成果は [長期計画](GOAL_LONG_TERM.md)、短期優先順位は [ORDER.md](../ORDER.md)、状況は [MILESTONES.md](MILESTONES.md)、作業手順は [DOT.md](DOT.md) を参照する。

## Active Goal

Plan `GHA-ACTIONS-STABLE-001` に沿って、現行リビジョンで失敗している 4 件の pytest を修正し、回帰を検出できる緑の検証入口を回復する。

- 完了条件。`pytest -q` が exit 0 で失敗 0 件・coverage 閾値 80% を満たし、対象 commit・コマンド・結果を Evidence に記録する。失敗があれば原因と未達範囲を同じ Work に残す。

## Next Action

Milestone Work: [MS-001-W1](MILESTONES.md#work-ms-001-w1)
