# GOAL_LONG_TERM — github-actions-actions

長期計画の正本は [PURPOSE.md](../PURPOSE.md) と [.concept/charter.yml](../.concept/charter.yml)。本書はその公開ミラーであり、短期の実行順序は [ORDER.md](../ORDER.md)、現在の実行状態は [MILESTONES.md](MILESTONES.md) を参照する。

## North Star

組織全体の開発効率と品質を向上させるAIネイティブなGitHub Actionsのハブを提供する（self-hosted runner 上の Claude Code CLI を活用）。

## Outcomes

- **MS-001 (done, P0)**: 13種のAI Actionsを提供・検証完了。証拠: `actions/` 13件・`instructions/`・`examples/`・pytest suite。
- **MS-002 (active, P0)**: Stabilization & Adoption。受入条件: 実環境で安定動作（エラー率<5%）、AIレビュー受入率>=70%・レビュー件数>=20、テレメトリー検証とプライバシーポリシー確立。
- **MS-003 (planned, P1)**: Organization-wide Rollout。受入条件: 採用リポジトリ数>=5、受入率>=75%、新規Actionには Example/Instruction/テスト必須（INV-003）。

## Dependencies

MS-001 → MS-002 → MS-003 の直列。MS-002 の受入率データ収集は実パイロットプロジェクトでの Action 実行（外部依存）を必要とする。

## Evidence

- `.concept/charter.yml`（2026-02-08 更新、milestones MS-001〜MS-003）。
- `metrics/review_metrics.json` は 2026-12-21 時点で test-repo エントリ10件のみ — 実レビューデータは未収集（MS-002 のオープン項目）。
- pytest suite は 2026-12-21 に全パスへ復帰（4件の time-bomb フィクスチャを修正）。

## Revision criteria

- `charter.yml` または `PURPOSE.md` の milestone 定義が変わったとき。
- MS-002 の受入条件が検証可能な形で満たされたとき（次は MS-003 へ進める）。
- ブロッカー解消（実レビューデータの収集開始）を外部から観測したとき。
