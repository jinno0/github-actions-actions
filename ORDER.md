# ORDER.md — github-actions-actions 短期計画（正本）

判定基準は [.concept/charter.yml](.concept/charter.yml) の success_metrics と
[pytest.ini](pytest.ini) の品質ゲート、実行分解は
[docs/MILESTONES.md](docs/MILESTONES.md)、専任ワーカーの手順は
[docs/DOT.md](docs/DOT.md)、機械投影は [REPO_METADATA.json](REPO_METADATA.json)
が担う。計画の原本を変えるときは投影を同一コミットで更新する。長期に
変わらない成果・依存・改訂基準は [全体計画](docs/GOAL_LONG_TERM.md) が
正本で、本ファイルは優先順・Plan ID・現在地と次の一手を保持する。

## 既存目的との関係

[PURPOSE.md](PURPOSE.md) の Phase 3（Stabilization & Adoption）が進行中で、
残る未達項目は「組織内プロジェクトへの導入とフィードバック収集」。導入自体は
外部リポジトリの採用判断に依存するため、本リポが単独で進められる範囲は
品質・文書面の維持。通常の保守は [LOOP.md](LOOP.md) の優先順、1 run 1 改善、
ハーネス着地に従う。専任の実行は個別の TAS 指示で対象・予算・権限が設定された
場合に限る。

## 現在地と証拠

| 経路・責務 | 観測した状態 | 次に必要な証拠 |
| --- | --- | --- |
| テストスイート → `pytest -q`（[pytest.ini](pytest.ini)、[tests/](tests/)） | 投入 commit `7fd9b7fe1eb8690eea4510e5e38cf7268f9e250a` で 4 failed / 496 passed / 2 skipped（2026-12-22 観測。`tests/test_calculate_acceptance_rate.py` 1 件、`tests/test_generate_telemetry_report.py` 3 件） | 修正後の同一条件での exit 0 実行結果。 |
| Action 構造 → `actions/`・`examples/`・`instructions/` | 13 の実 Action すべてに action.yml・example・instruction が揃う（2026-12-21 構造チェック。本コミットで `actions/`・`examples/`・`instructions/` に差分なし）。 | 新規・変更 Action ごとの3点揃いと Dry Run CI の結果。 |
| 導入文書 → README・ADOPTION_GUIDE・instructions/ | README の Action 一覧と `actions/` の実体が一致。 | 変更後のドキュメント・実装の照合結果。 |

## 優先順と到達条件

| 優先 | Plan ID | 利用者が得る状態 | 維持・変更・次段階の条件 |
| --- | --- | --- | --- |
| P1 | PLAN-TEST-GREEN | `pytest -q` が exit 0 のテストスイート | [MS-001](docs/MILESTONES.md#ms-001-テストスイートの緑化) で失敗 4 件を解消し、以後は緑を維持する。 |
| P2 | PLAN-ACTION-STRUCTURE | 常に3点揃いの Action セット | Action 追加・変更ごとに構造チェックと Dry Run CI を通す。欠落が見つかれば修復を最優先化する。 |
| P3 | PLAN-ADOPTION-READINESS | 導入判断に使える最新の文書面 | README・ADOPTION_GUIDE・instructions/ が実装と一致する。組織内導入そのものは外部採用待ちで、本リポ側の条件が揃えば再評価する。 |

Plan ID はリポ内で一意・安定の識別子で、commit・文言・再試行で変更しない。Work ID との対応は
[マイルストーン](docs/MILESTONES.md#plan-id-と-work-id) の表が正本。TAS Task Packet が
business_id / goal_id@revision / business_activity_id を提供しないため、計画はリポの既存目的
（PURPOSE.md）に接続し、事業参照は `none` とする。計画を再評価するのは、上流 ID・目的・制約の
変更、受入の完了または失敗、計画スコープ内の新証拠、リンク欠落・重複の検出のいずれかに限る。

次の一手は MS-001 で `pytest -q` の失敗 4 件を解消すること。終えたら同じ計画内で
次に実行可能な候補を [LOOP.md](LOOP.md) の優先順に従って選ぶ。
