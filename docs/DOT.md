# DOT — github-actions-actions 作業手順

このリポジトリで通常の worker が作業する際の手順。目的は [PURPOSE.md](../PURPOSE.md)、
憲法は [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)、継続ループは [LOOP.md](../LOOP.md)、
現在の作業と受入条件は [GOAL.md](GOAL.md) と [MILESTONES.md](MILESTONES.md) を参照。

## 対象範囲

- `actions/` — 各GitHub Action（action.yml + scripts）
- `scripts/` — メトリクス・レポート生成スクリプト
- `tests/` — pytest スイート（`pytest.ini` で addopts を指定）
- `instructions/`, `examples/`, `docs/` — 導入ガイドと検証ワークフロー例

## 利用可能なコマンド

```bash
python3 -m pytest -q                 # 検証（addopts に pytest-cov が必要）
python3 -m pytest -q -o addopts=     # カバレッジ無しの高速検証
python3 tools/commit_guard.py        # commit guard のルール確認
```

## 作業手順

1. [GOAL.md](GOAL.md) の `## Next Action` リンク先の Work を確認する。
2. Work の `Task:` に沿って最小差分で実装する（1 run = 1 改善、LOOP.md 準拠）。
3. `Acceptance:` に書かれた検証コマンドを実行し、結果を確認する。
4. 変更ファイルのみ `git add` して commit する（Conventional Commits）。
5. Work が受入条件を満たしたら MILESTONES.md の該当 Work の Status を更新し、
   GOAL.md の Next Action を次の作業へ移す。

## 安全境界

- push / force-push / 履歴改変 / deploy は worker では行わない（LOOP.md 禁止事項）。
- 秘密（`.env`・トークン）の読み出し・コミット・本番 API 実呼び出しは禁止。
- 依存のメジャー更新・破壊的リファクタは 1 run では行わない。
- このリポジトリの着地は通常の PR 経路（TAS merge 担当へ引き継ぎ）。

## 見出しと参照の維持

- `GOAL.md` / `MILESTONES.md` / `DOT.md` の見出しを変更した場合は、
  相互リンクと `MILESTONES.md#work-<id>` アンカー（小文字）を再確認する。
- Action やスクリプトの公開インターフェース（action.yml の inputs/outputs、
  CLI 引数）を変更した場合は `instructions/` の該当ガイドと `examples/` を同じ変更で更新する。
