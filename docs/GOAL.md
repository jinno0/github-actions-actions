# GOAL

Updated: 2026-12-15

長期の正本は [PURPOSE.md](../PURPOSE.md) と [.concept/charter.yml](../.concept/charter.yml)、状況は [MILESTONES.md](MILESTONES.md)、ワーカー手順は [DOT.md](DOT.md)、継続作業の規則は [LOOP.md](../LOOP.md)。

## Active Goal: テストスイートの健全性回復（Phase 3 への足場）

charter MS-002（Stabilization & Adoption、P0・active）の受入「全Actionsが実環境で安定動作」に向け、まず開発者向け品質ゲートの pytest スイートを緑に戻す。commit 93c5f55 で `pytest -q` は 4 failed / 496 passed / 2 skipped（2026-12-15 観測）。

## Next Action

Milestone Work: [GAA-001](MILESTONES.md#work-gaa-001)
