# DOT - github-actions-actions Worker Instructions

現行ワーカー（人間・AIエージェント両方）向けの手引き。目的は [PURPOSE.md](../PURPOSE.md)、絶対ルールは [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)、憲法が参照する唯一の改善ループは [LOOP.md](../LOOP.md)、現行の目標と次手は [GOAL.md](GOAL.md)、成果と受入条件は [MILESTONES.md](MILESTONES.md)、短期優先順位は [ORDER.md](../ORDER.md) をそれぞれ正本とする。本ファイルはそれらの要約であり、矛盾時は正本が優先する。

## 作業の入口

1. [GOAL.md](GOAL.md) の `## Next Action` が指す [MILESTONES.md](MILESTONES.md) の Work を1件だけ実行する。
2. Work の `Acceptance:` に書かれた検証コマンドで結果を確認する。
3. 検証が通ったら Work の状態を更新し、GOAL.md の Next Action を次の成果へ移す。

## 検証コマンド

- テスト: `python3 -m pytest -q`（pytest.ini の addopts は pytest-cov を要求する。未導入環境では `python3 -m pytest -q -o addopts=""` を使う）
- commit guard: `python3 tools/commit_guard.py`（commit-msg hook から同じものが走る）
- Action 定義の妥当性: 各 `actions/*/action.yml` の YAML 構文確認（例: `python3 -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" actions/<name>/action.yml`）

## 安全境界

- SYSTEM_CONSTITUTION.md の非目標（Workflow テンプレート、アプリ固有 CI/CD、Runner 管理、非 Composite Action）を扱わない。
- 既存 Action の inputs 削除・非互換変更は禁止（破壊的変更は新メジャーバージョンで）。
- 秘密情報をリポジトリに格納しない。Secret は呼び出し元から渡す設計を維持する。
- deploy・リリース・対外送信は実行しない。着地は PR 経由のみ。

## リファクタリング手順

- 触る層は LOOP.md の候補順（失敗テスト → TODO/FIXME → ドキュメント不整合）に従う。
- 実例: 失敗テスト1件を直す場合、`python3 -m pytest -q -o addopts="" tests/test_calculate_acceptance_rate.py -x` で最小再現 → 該当スクリプト（`scripts/calculate_acceptance_rate.py`）の該当関数のみ修正 → 同コマンドで green 確認 → 全テスト実行で回帰確認。`scripts/` 配下の計測スクリプトは metrics レポート生成（`chore: Update ... [skip ci]` commit）から呼ばれるため、出力形式の互換性を保つ。

## Commit 規則

- 1 commit = 1 目的。Conventional Commits 形式（`fix:`, `feat:`, `docs:` など）。
- commit 時は `tools/commit_guard.py`（COMMIT_GUARD.json の規則）が登録必須パス（README.md, PURPOSE.md, REPO_ENVIRONMENT.json, docs/DOT.md, tools/commit_guard.py, GOAL/MILESTONES ペア）の追跡を検査する。これらを削除する変更は正当理由のない限りブロックされる。

## ハンドオフ

- 実装・検証済みの変更は `tas/auto/*` ブランチから PR を作成し、既存の TAS merge スコープに渡す。直接 main への push・merge はしない。
- 自己解決不能な外部依存が残る場合は GOAL.md の Active Goal / Next Action を `none` にし、待機根拠を MILESTONES.md 側の見出しに残す。
