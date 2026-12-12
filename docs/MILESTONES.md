# github-actions-actions — 実行マイルストーン

長期の目的・非目標・成功条件の正本は [PURPOSE.md](../PURPOSE.md)、絶対ルールは
[SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)、作業順と禁止事項は
[LOOP.md](../LOOP.md)・[AGENTS.md](../AGENTS.md) にある。本書はフェーズを
検証可能な Work 単位へ分解する。目標や受入条件を独自に追加しない。

Plan-Status: in_progress

## MS-P3: Phase 3 Stabilization & Adoption

Outcome: 公開済みの各 Action が、AGENTS.md の構造標準と CI（test-all-actions.yml）の
判定に沿った一貫した品質で維持され、組織内プロジェクトへ導入できる状態になる。
Acceptance: PURPOSE.md Phase 3 の残項（組織内導入とフィードバック収集）の前提として、
構造標準・文書・検証の不一致が解消され、`python3 -m pytest -q` が合格する。
Status: in_progress
依存: Phase 1・2 は完了済み（PURPOSE.md 参照）。組織内導入そのものはリポジトリ外の
活動であり、本マイルストーンは導入可能な品質の維持に限定する。
次の作業: 下記の ready な Work を 1 件実行する。

### Work P3-001-templates-consistency

Status: ready
Task: [AGENTS.md](../AGENTS.md) の「新しい Action を追加する際のチェックリスト」は
`actions/{name}/templates/*.txt` の存在を必須としているが、
[`.github/workflows/test-all-actions.yml`](../.github/workflows/test-all-actions.yml)
は templates 不在を警告のみで許容しており、実際に templates を持たない Action
（auto-merge, bulk-merge-prs, bulk-rebase-prs, pr-review-enqueuer, publish-pr,
review-auto-merge）が存在する。各 action.yml を確認して不一致を解消する:
(a) AIプロンプトを action.yml 内にハードコードしている Action は、AGENTS.md の
テンプレート切り出し規約に従い `templates/` へ最小構成で移す;
(b) プロンプトを使わない Action だけが残る場合は、チェックリストを
「プロンプトを使う Action は templates/ を必須とする（CI と同じ判定）」へ修正する。
LOOP.md の「1 run = 1 改善」と禁止事項（push・deploy 等）に従い、
超える場合は残件を本書の次候補として記録する。
Acceptance: AGENTS.md のチェックリスト記述と test-all-actions.yml の判定が矛盾しない
状態になる。完了報告に (1) 正本とした側とその根拠、(2) 変更したファイル一覧、
(3) `python3 -m pytest -q` の実行結果、が記録される。変更なしと判断した場合は、
全 Action が現行ルールを満たすことを確認したコマンドと結果を記録する。
