# ORDER - github-actions-actions 短期計画

長期計画の正本は [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)。現行の実行ポインタは [docs/GOAL.md](docs/GOAL.md)、成果と受入条件は [docs/MILESTONES.md](docs/MILESTONES.md)、ワーカー手引きは [docs/DOT.md](docs/DOT.md)。

## 優先順位（現時点）

1. **テスト green 化**（P0）: 品質計測系スクリプトの4失敗と tests/scripts の collection error を解消する。Acceptance: `python3 -m pytest -q` が exit 0。→ [docs/MILESTONES.md](docs/MILESTONES.md) Work pytest-restore-green
2. **品質メトリクスの継続観測**（P1）: テスト green 後、metrics 更新 commit（`chore: Update ... [skip ci]`）が正しい値を生成し続けることを確認する。
3. **導入ドキュメントの追従**（P2）: README/instructions/ と実装の不整合は LOOP.md の候補順で随時解消する。

## 制約

- SYSTEM_CONSTITUTION.md の非目標・進化ルールを守る。
- 破壊的変更は新メジャーバージョンで行う。
- 着地は PR 経由のみ（TAS merge スコープ）。

## Plan ID マッピング

- Plan `stabilization` = 長期計画の成果1〜2 → 上記優先順位 1〜2。
- Plan `adoption` = 長期計画の成果3〜4 → 上記優先順位 2〜3（テスト green 化を前提）。
