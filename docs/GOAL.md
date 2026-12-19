# GOAL

Updated: 2026-12-14

## 正本への参照

- [長期計画](../ORDER.md)
- [状態の正本と再確認条件](MILESTONES.md)
- [ワーカー標準指示](DOT.md)
- [自律 run 命令](../LOOP.md)
- [目的](../PURPOSE.md)

## Active Goal: 時間依存 fixture の失敗を解消しテストスイートを緑に戻す（2026-12-14）

固定日付 fixture（`2026-02-0x`）が now-relative フィルタ窓を外れたため、`python3 -m pytest -q` が 4 failed / 496 passed / 2 skipped（基準 `2c152c9`、python3.13 / pytest 8.4.2 / `--no-cov` で観測）。失敗4件は同一原因で、テスト側の修正で緑化できる。

## Acceptance

- `tests/test_generate_telemetry_report.py` の3件と `tests/test_calculate_acceptance_rate.py` の1件が pass し、`python3 -m pytest -q` が exit 0・失敗0件となる。
- 差分は tests/ 配下のみ。実装コード・フィルタ仕様・assertion 強度は変更しない。

## Status (2026-12-14)

計画基盤（ORDER.md・MILESTONES.md・DOT.md・REPO_METADATA.json）を初版として整備し、WP-01 を `ready` として接続した。WP-02 は WP-01 依存で `pending`。採用・テレメトリー証拠（MS-003）は外部依存で blocked。

## Next Action

Milestone Work: [WP-01](MILESTONES.md#work-wp-01)
