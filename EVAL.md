# EVAL — github-actions-actions 成果評価

作業の開始・再開・成果受入時に、対象の commit、マイルストーン、実物と実行結果を照合する。目的・優先順・移行条件は [計画](ORDER.md)。

## 判定に使う現状

- 2026-12-14、基準 `2c152c9` での観測: 13 action（action-fixer・auto-document・auto-merge・auto-rebase・auto-refactor・bulk-merge-prs・bulk-rebase-prs・pr-review-enqueuer・publish-pr・release-notes-ai・review-and-merge・review-auto-merge・spec-to-code）が `action.yml`・example・instruction を持ち、そのうちプロンプト使用の7 action（action-fixer・auto-document・auto-rebase・auto-refactor・release-notes-ai・review-and-merge・spec-to-code）が `templates/` を持つ（INV-001/INV-002 相当）。
- `metrics/review_metrics.json` の10標本は `test-repo-1`/`test-repo-2` の fixture（最新 2026-02-07）。`metrics/acceptance_rate.json`（2026-12-13 生成、commit 2c152c9）は `action=unknown`・`suggestions_made=0`・entries 11。実レビューの計測は未確認。
- pytest 基盤（`tests/`・`pytest.ini`・`python3 -m pytest -q`）と Dry Run CI（`.github/workflows/test-all-actions.yml`）が存在する。docs-only の変更では製品 suite を再実行しない（[LOOP.md](LOOP.md)・skill 規約）。

## 成果ごとの検証

受入条件・状態・依存の正本は [マイルストーン](docs/MILESTONES.md)。

| 対象と手順 | 期待値の出典 | 合格の証拠 | 不合格・未確認と次の判断 |
|---|---|---|---|
| MS-001 MVP。charter の指定条件と、各 action の action.yml・example・instruction（プロンプト使用 action は templates/ も）の存在を `git ls-tree` / `ls` で照合する。 | [.concept/charter.yml](.concept/charter.yml) MS-001 acceptance、INV-001/002 | 13 action 全てで必須ファイル（action.yml・example・instruction、プロンプト使用 action は templates/）が存在し、charter が status=done を記録する。pytest の現行全件結果は docs-only 適用では未実測として扱う。 | 必須ファイルの欠落があれば該当 action を修正候補として MILESTONES の次の一手に記録する。 |
| MS-002 Stabilization & Adoption。`python3 scripts/calculate_acceptance_rate.py` の実行結果、`metrics/review_metrics.json`・`metrics/acceptance_rate.json`、telemetry 集約結果を Acceptance と照合する。 | charter MS-002 acceptance（受入率>=70%・レビュー>=20件・エラー率<5%） | 実レビューの標本数・受入率・エラー率の実測値が記録され、閾値との比較ができる。判定表（WP-01）で各収集経路の欠測原因が分類される。 | 実データがない間は未確認とし、WP-01 の判定表と解除条件に従う。fixture 標本を実績として数えない。 |
| MS-003 Organization-wide Rollout。導入先リポジトリ数と受入率の観測値を照合する。 | charter MS-003 acceptance（採用>=5・受入率>=75%・INV-003） | 導入先の一覧と各リポでのワークフロー稼働証拠、受入率の実測値。 | MS-002 未受入の間は着手しない。導入実績が確認できなければ未確認とする。 |
| 計画文書の整合。GOAL の Next Action が MILESTONES の `## Work` 節にある一意な `Status: ready` Work ID を指し、各 `### Work` の直下が `Status:`/`Task:`/`Acceptance:` の3行、各 WP の `Plan Ref` が PLAN-GHA-001 を指すことを照合する。 | ORDER.md「更新手順」、TAS ready gate | `grep -c "^Status: ready" docs/MILESTONES.md` が 1 で、GOAL のリンク先見出し `### Work <ID>` が MILESTONES に一意に実在し、直下3行形式を満たす。 | 参照切れ・重複・ready 不在・3行形式の崩れがあれば同じ変更で修正して再照合する。 |

合格した段階は証拠を該当 MS 節に記し、後続は依存と実行権限が揃った作業へ進む。未確認では不足した証拠と取得条件を残し、許可された独立作業を続ける。
