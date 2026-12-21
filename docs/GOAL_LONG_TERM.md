# GOAL_LONG_TERM.md — github-actions-actions 全体計画（正本）

長期にわたって変わらない成果・依存・証拠と改訂基準を正本として置く。
短期の優先順・Plan ID・現在地と次の一手は [ORDER.md](../ORDER.md)、
判定基準は [EVAL.md](../EVAL.md)、実行分解は [MILESTONES.md](MILESTONES.md)、
専任ワーカーの手順は [DOT.md](DOT.md) が担う。機械投影は
[REPO_METADATA.json](../REPO_METADATA.json) で、本ファイルを変えるときは
投影の long_term 出典と blob を同一コミットで更新する。

## 目的と依存

[PURPOSE.md](../PURPOSE.md) と [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)
が定める目的は、組織全体の GitHub Actions ワークフローで使う共通 Composite
Actions の信頼できる唯一のソースを提供すること。Self-hosted runner 上の
Claude Code CLI を活用した文脈理解型の自動化（レビュー・修正・文書生成）を
実現する。Action の実行は利用側リポジトリの self-hosted runner と Claude
Code CLI に依存し、本リポは Action 実装・利用例・導入ガイド・検証を担う。
組織内プロジェクトへの導入とフィードバック収集は外部の採用判断に依存する。

## 恒久の成果と証拠

- 公開 Action が動作する構造を保つ（PLAN-ACTION-STRUCTURE）:
  `actions/{name}/action.yml`、`examples/{name}-example.yml`、
  `instructions/{name}.md` の3点が揃い、Dry Run 検証
  `.github/workflows/test-all-actions.yml` がパスする。
- テストスイートが緑である（PLAN-TEST-GREEN）: 対象コミットで
  `pytest -q` が exit 0。失敗の解消は assert 弱化・skip・対象削除によらない。
- 導入可能な文書面を保つ（PLAN-ADOPTION-READINESS）:
  [README](../README.md)、[ADOPTION_GUIDE](../ADOPTION_GUIDE.md)、
  `instructions/` が実装と一致し、組織内リポジトリが `uses:` で呼び出せる。

優先順と Plan ID の対応は [ORDER.md の優先順と到達条件](../ORDER.md#優先順と到達条件)
を正本とする。各成果の受入証拠は
[マイルストーンの Evidence](MILESTONES.md#plan-id-と-work-id) を参照する。

## 改訂基準

計画を再評価するのは、上流 ID・目的・制約の変更、受入の完了または失敗、計画
スコープ内の新証拠、リンク欠落・重複の検出のいずれかに限る。TAS Task Packet が
business_id / goal_id@revision / business_activity_id を提供しないため、計画は
リポの既存目的（PURPOSE.md）に接続し、事業参照は `none` とする。
