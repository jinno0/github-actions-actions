# ORDER.md — github-actions-actions 短期優先順位

Plan ID: `GHA-ACTIONS-STABLE-001`。事業参照は none。持続する成果と計画境界は [長期計画](docs/GOAL_LONG_TERM.md)、実績と受入証拠は [MILESTONES](docs/MILESTONES.md)、直近の実行入口は [GOAL](docs/GOAL.md)、作業手順は [DOT](docs/DOT.md) を参照する。

計画基準: 2026-12-24 / `9176554211164d78963cfc8e41296106c9265742`。

## 短期の成果と優先順位

1. **MS-001 — 検証入口の緑化**。現行リビジョンで失敗する 4 件の pytest（`tests/test_calculate_acceptance_rate.py`・`tests/test_generate_telemetry_report.py`）を最小修正で回復し、`pytest -q` を exit 0 にする。[MS-001-W1](docs/MILESTONES.md#work-ms-001-w1) で達成。
2. **MS-002 — 採用状況の測定証拠**。`scripts/scan_adoption.py` とメトリクス生成パイプラインを現行リビジョンで実行し、PURPOSE Phase 3 の「導入とフィードバック収集」の現状証拠を `metrics/` に残す。現在の Work は [MS-002-W1](docs/MILESTONES.md#work-ms-002-w1)。

MS-002 は MS-001 の緑の検証入口に依存する。各 Work の具体的な Acceptance と状態は [MILESTONES](docs/MILESTONES.md) に記録する。

## 実行制約

- `docs/GOAL.md` の `Next Action` が唯一の通常実行入口。ready Work は同じ公開 commit の [MILESTONES](docs/MILESTONES.md) に一意に定義する。
- 検証入口は `pytest -q`（coverage 閾値 80%）と Action 構造チェック（AGENTS.md の Dry Run 手順）。同一 commit・同一条件の成功証拠は再利用する。
- LOOP.md の禁止事項（push・deploy・リリース・秘密の取り扱い）を破らない。文書だけの変更では製品 suite を再実行しない。

## 短期計画の見直し

Work の優先順位や依存が変わったとき、[MILESTONES](docs/MILESTONES.md) と [GOAL](docs/GOAL.md) を同じ変更で更新する。全 Work の Acceptance を根拠付きで確認した後に、[長期計画](docs/GOAL_LONG_TERM.md) の出口条件を再評価する。
