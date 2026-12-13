# MILESTONES — github-actions-actions

長期計画の正本は [PURPOSE.md](../PURPOSE.md)（Phase 3: Stabilization & Adoption）。1 run の候補選択・時間分割・禁止事項は [LOOP.md](../LOOP.md)、受入判定は各 Work の `Acceptance:` を正本とする。

Plan-Status: in_progress

## MS-001: 公開 Actions とドキュメントの一致（Phase 3 安定化）

Outcome: `actions/` の各 Action が `examples/`・`instructions/`・README の記載どおり導入・検証でき、手順と実装の不一致が残らない。
Acceptance: 各 ready Work の `Acceptance:` が実コマンドの記録で検証される。
Status: in_progress

### Work W-2026-12-13-01

Status: ready
Task: `examples/` 直下の各 `*-example.yml` について、使用している `with:` キーと `uses:`/トリガー条件が対応する `actions/<name>/action.yml` の `inputs:` 定義および `instructions/<name>.md` の記載と一致するかを1件ずつ照合し、不一致（未定義 input の使用・必須 input の欠落・廃止手順の記載）を最小差分で修正する。`actions/_shared/` と `actions/lib/` は Action ではないため対象外とする。
Acceptance: 全 `examples/*-example.yml` が `python3 -c "import yaml; yaml.safe_load(...)"` で読み込め、各例の `with:` キーが対応 action.yml の `inputs:` にすべて存在することの一覧記録（action 名・確認したキー・一致/修正の別）を完了報告に残すこと。不一致が無かった場合も照合一覧を証拠として残し、修正があれば [AGENTS.md](../AGENTS.md)「ローカルでのテスト」の構造チェックを実行した記録を添える。
