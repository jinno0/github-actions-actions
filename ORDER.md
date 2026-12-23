# ORDER.md — github-actions-actions 短期計画

長期方針: [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)。現在の一手: [docs/GOAL.md](docs/GOAL.md)。Work と受入条件: [docs/MILESTONES.md](docs/MILESTONES.md)。

## 計画ノード

|順序|Plan ID|計画ノード|状態|優先理由|
|---|---|---|---|---|
|1|PLAN-MS-002|MS-002 Stabilization & Adoption|実行波|スイートの緑化と品質証拠の維持が組織採用の前提|
|2|PLAN-MS-003|MS-003 Organization-wide Rollout|後続|MS-002 の採用実績が進入条件|

## 事業参照

Task Packet（OI-20261223-235）に business_id / goal_id / business_activity_id の提供なし。`none` としてリポ目的（PURPOSE.md / .concept/charter.yml）に接続する。非公開IDや事業本文は複製しない。

## 直近の成果と制約

- 2026-12-23 観測: `pytest -q` で 496 passed / 4 failed / 2 skipped、coverage 86.96%。失敗は tests/test_generate_telemetry_report.py（3件）と tests/test_calculate_acceptance_rate.py（1件）で、fixture の固定日付 2026-02-04 が陳腐化した時刻依存 assertion が原因。
- 制約: SYSTEM_CONSTITUTION.md の破壊的変更禁止と Human-in-the-Loop。LOOP.md の禁止事項（push・リリース・deploy・秘密の取り扱い）は driver 側の既定として維持する。
- Work の受入条件は docs/MILESTONES.md の各 `### Work ID` に従う。実行ワーカーの手順は docs/DOT.md。
