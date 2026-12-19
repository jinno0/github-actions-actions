# ORDER — github-actions-actions 長期計画（正本）

[現在のゴール](docs/GOAL.md)

この文書が長期計画の内容の正本である。実行用の分解は [docs/MILESTONES.md](docs/MILESTONES.md)、現在のゴールと次の1件は [docs/GOAL.md](docs/GOAL.md)、ワーカー標準指示は [docs/DOT.md](docs/DOT.md)、メタデータ投影は REPO_METADATA.json が担う。
初版: 2026-12-14 — 長期計画正本が未配置だったため、owner指示 OI-20261214-315（dot-milestone-loop 適用）により新設した。

## 既存目的との関係

- [PURPOSE.md](PURPOSE.md) が製品目的の正本: 「AIネイティブなGitHub Actions」と標準化ツールのハブ。成功条件は組織内複数リポジトリでの採用と AI 提案受入率の継続向上。
- 自律 run の命令の正本は [LOOP.md](LOOP.md)（1 run = 1 改善、候補優先順位、commit 1件、push/deploy/対外送信禁止）。本書はそれを複製・変更しない。
- `.concept/charter.yml` は概念同期管理の製品マイルストーン正本（MS-001 done / MS-002 active / MS-003 planned）。本書の計画ノードは charter の成果・受入条件を参照し、内容を複製しない。
- 憲法 [SYSTEM_CONSTITUTION.md](SYSTEM_CONSTITUTION.md) と開発規約 [AGENTS.md](AGENTS.md) を上書きしない。

## 計画キー（事業参照と Plan ID）

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|PLAN-GAA-001|none（Task Packet に事業参照の提供なし。リポ既存目的に接続）|none|none|none|本リポジトリ（actions/・scripts/・tests/・docs/・examples/・instructions/・統治文書）|[MS-001〜MS-005](docs/MILESTONES.md)|

ID列が計画キー。HEAD・日付・説明文・Work状態はキーに含めない。
当該計画を再評価する条件: 上流ID/承認状態の変化、owner による目的・制約変更、受入の完了または失敗、計画範囲内の新証拠による前提崩壊、リンク欠落・重複の検出。計画キーと受入証拠が有効でスコープ内に差分がなければ全体を再分析しない。

## 到達点（2026-12-14 照合、基準 `2c152c9`）

- 13件の AI Actions が `action.yml`＋`templates/` を備え、examples/・instructions/・README 索引が揃い、AGENTS.md の構造標準を満たす（charter MS-001 done）。
- テスト: `python3 -m pytest -q`（python3.13 / pytest 8.4.2 / `--no-cov` で観測）が **4 failed / 496 passed / 2 skipped**。4件の失敗は固定日付 fixture（`2026-02-0x`）が now-relative フィルタ窓を外れた同一原因。
- メトリクス: `scripts/calculate_acceptance_rate.py` と `metrics/acceptance-rate-baseline-2026-02-07.md`（ドラフトベースライン）が存在。`metrics/review_metrics.json` は test-repo データのみ。
- 採用診断: `docs/data_collection_diagnosis.md` が「実パイロット導入なし・実テレメトリー収集なし」を記録済み（ADOPTION.md は placeholder）。

## 現状との差（ギャップ）

1. テストスイートが赤 — 固定日付 fixture が経時でフィルタ窓外れ。他5ファイルにも同型の固定日付リテラルが残り、将来失火する潜在箇所が未分類。
2. charter MS-002 の採用指標（受入率≥70%・レビュー20件・エラー率<5%）は実測データがなく外部依存 — 組織内パイロット導入と実テレメトリー収集が先行条件。
3. charter MS-003（組織展開・採用≥5 repo・受入率≥75%）は MS-002 完了に依存。

## 長期到達点

PURPOSE の成功条件どおり、組織内複数リポジトリでこれらの Actions が採用され、AI 提案の受入率が継続的に向上する。直近の到達点は、緑のテストスイートで全 Action が検証可能な状態を回復すること。

## 優先順・依存・出口条件

現行の状態と個別の受入条件は [マイルストーン](docs/MILESTONES.md)。

1. MS-001 計画基盤整備（本 run で整備、achieved）。
2. MS-002 テスト基盤の安定化（WP-01 着手可 → WP-02 潜在 fixture 分類）。
3. MS-003 採用・テレメトリー証拠（外部依存: パイロット導入と実データ収集が先）。
4. MS-004 組織展開（MS-003 完了に依存）。
5. MS-005 計画保守・メタデータ鮮度（継続）。

製品の出口条件は MS-003・MS-004 の受入条件が満たされること。達成を証拠で確認できた場合に限り、状態の正本である本書に `Plan-Status: achieved` を記す。

## 次の一手

[WP-01](docs/MILESTONES.md#work-wp-01) — 固定日付 fixture が原因の4件のテスト失敗を修正し、`pytest -q` を緑に戻す。

## 更新手順

- 状態変更時は ORDER.md・docs/MILESTONES.md・docs/GOAL.md・REPO_METADATA.json を同一コミットで整合させる。`source_hash` は `git hash-object` の実測値のみ使う。
- 検証: `git hash-object -- ORDER.md docs/GOAL.md` の出力が REPO_METADATA.json の各 `source_hash`（`git-blob:` 接頭辞を除く値）と一致すること。
- 新しい証拠がなければ日付だけの更新や全文の再作成はしない。WP の状態変化は MILESTONES.md を先に更新し、本書の「次の一手」は ready Work へ追従させる。
