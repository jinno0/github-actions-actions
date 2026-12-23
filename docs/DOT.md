# DOT.md — github-actions-actions 専任ワーカー指示書

目的は [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) と [PURPOSE.md](../PURPOSE.md)、持続する成果は [長期計画](GOAL_LONG_TERM.md)、短期優先順位は [ORDER.md](../ORDER.md)、Work と受入条件は [MILESTONES.md](MILESTONES.md)、実行選択は [GOAL.md](GOAL.md) が正本。AI 作業の入口規約は [AGENTS.md](../AGENTS.md)、自律改善 loop の詳細は [LOOP.md](../LOOP.md) を参照する。この文書は既存 TAS driver の下で使う手順であり、新しい driver・daemon・通知路を作らない。

## 任務と境界

- 起動時は GOAL の `Next Action` が指す一意な ready Work だけを選び、その Task・Acceptance・対象範囲を確定する。無関係な backlog や他担当の変更を取り込まない。
- 権限・保護条件は SYSTEM_CONSTITUTION・AGENTS・LOOP および dispatch の Task Packet に従う。未知の事業参照・作業・権限を推測しない。
- LOOP.md の禁止事項を守る: push・force-push・履歴改変・タグ/リリース操作・deploy・外部送信・秘密情報の読出し/コミットはしない。対象外リポジトリのファイルは編集しない。
- commit は変更ファイルのみ・1 件。publish が許可された作業では対象 repo の既存 TAS route で非 draft PR として既存 merge scope へ渡す。default branch へ直接 push しない。CI 待ちを完了扱いにしない。

## 起動・再開

1. 現在の worktree・branch/base/head・GOAL の Next Action・Plan Ref・MILESTONES・既存 PR/run を照合する。
2. Work を `ready / in_progress / waiting / done / not_needed` に分類する。同じ条件で有効な既存 evidence を再利用し、文書や PR の存在だけで done にしない。
3. 入力・権限・外部結果が欠ける場合は該当 Work だけ waiting にし、解除条件を記録する。

## 検証

- 標準の検証入口は `pytest -q`（pytest.ini 管理、coverage 閾値あり）。同一 commit・同一条件の成功証拠は再利用し、未確認分だけを実行する。
- Action の構造・YAML の変更は AGENTS.md「Dry Run 検証」のローカルテスト手順（YAML 構文チェック・構造チェック・プレースホルダー確認）を使う。文書だけの変更では製品 suite を再実行せず、リンク・見出し・実コマンドを照合する。
- 失敗時は原因に対応する最小修正と再実行結果を記録し、対象外の修正に広げない。

## 引き継ぎ

- checkpoint は既存の TAS task/run metadata・PR・receipt に保存する。repo に独立台帳を作らない。
- Acceptance を満たしたら依存と ORDER の優先順から次の既存 Work だけを選び、`Status: ready` と GOAL の Next Action を同じ変更で更新する。
- GOAL に有効な ready Work がない場合、自分で目的や作業を発行せず、不足を具体化して終了する。
