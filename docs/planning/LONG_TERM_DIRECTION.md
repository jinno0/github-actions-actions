# AI Hub Actions — 長期方針

計画確認日: 2026-12-14。基準: github-actions-actions の default commit `2c152c935b824c466f8991a0f40a7ecd71efa866`。
文書の役割: このrepoの長期方針とPlan IDの正本。実行内容・受入条件は [MILESTONES.md](../MILESTONES.md)、着手する一手は [GOAL.md](../GOAL.md)、ワーカー指示は [DOT.md](../DOT.md) が持つ。目的そのものは [PURPOSE.md](../../PURPOSE.md)。

## 目的と変更してはいけない条件

- 目的: AIネイティブなGitHub Actions と標準化ツールを提供するハブ（[PURPOSE.md](../../PURPOSE.md)）。Self-hosted runner 上の Claude Code CLI で文脈を理解した自動化を実現する。
- 保護制約・権限: [SYSTEM_CONSTITUTION.md](../../SYSTEM_CONSTITUTION.md)（composite action のみ・組織横断的再利用・セキュリティ最優先・`@main` 不使用のバージョン管理）と [LOOP.md](../../LOOP.md)（bounded task・1 run = 1 改善・最小変更・push/deploy 禁止・時間分割）。
- 責務境界: runner 管理・workflow テンプレートは github-actions-hub / github-actions-templates の所管（SYSTEM_CONSTITUTION.md「役割分担」）。このrepoは Action の実装・Action 単位のテスト・バージョン管理だけを所有する。

## 事業ゴールと計画IDの対応

| Plan ID | Business ID | Goal ID@Revision | Business Activity ID | 許可済みTask/Receipt Ref | 対象範囲 | 計画ノード |
|---|---|---|---|---|---|---|
| GAA-P001 | none（今回のTask Packetに許可済み事業参照なし） | none | none | none | `tests/` `scripts/` | [GAA-P001 検証スイートの緑化と保守](#gaa-p001-検証スイートの緑化と保守) |
| GAA-P002 | none（同上） | none | none | none | `metrics/` `docs/` `examples/` | [GAA-P002 採用状況の観測とフィードバック収集](#gaa-p002-採用状況の観測とフィードバック収集) |

事業参照は提供されていないため、この計画はリポ目的（PURPOSE.md）を起点とする。事業ID・定義本文は推測・複製しない。Plan ID はこのrepo内で一意に発行した安定IDであり、文言・commit・再試行で変更しない。この表のID列が計画キー（repository ID + Business ID + Goal ID@Revision + Business Activity ID + Plan ID。未提供の事業IDはキーに含めない）。別台帳や内容hashは作らない。HEAD・日付・Work状態はキーに含めない。
この計画を再評価するのは、受入完了または失敗、所有者による目的・制約変更、対象範囲内の新証拠が前提を崩す場合、共通契約変更、リンク欠落・重複の検出時に限る。

## 全体構造と現在地

| 実際の経路/責務 | コード・契約 | 状態 | 証拠と観測日 | 残る原因 |
|---|---|---|---|---|
| Action 実装（15系統）とテンプレート分離 | `actions/*/action.yml` `actions/*/templates/` | 実装済み | AGENTS.md「Action構造標準」の実装一覧表、2026-12-14 観測 | なし |
| 利用例・利用ガイド | `examples/*-example.yml` `instructions/*.md` | 実装済み | ディレクトリ実測（examples 14例・instructions 14ガイド）、2026-12-14 観測 | なし |
| 単体・統合テストスイート | `tests/` `pytest.ini` | 限定受入済み（4件失敗中） | `PYTHONPATH=` 環境で `python3 -m pytest -q -o addopts="--tb=short -q"` → 4 failed / 496 passed / 2 skipped、2026-12-14 観測 | `tests/test_generate_telemetry_report.py` 3件・`tests/test_calculate_acceptance_rate.py::TestCliInterface` 1件が失敗 |
| 組織内プロジェクトへの導入とフィードバック収集 | `metrics/` `docs/quality_metrics_methodology.md` | 証拠不足（個別導入の受入receiptなし） | metrics スクリプトとADOPTION_GUIDE.md は存在、対象別受入は未観測、2026-12-14 観測 | 対象repoごとの導入判断と受入証拠が未収集 |

観測時の実行環境: `PYTHONPATH` を空にした環境（未設定時は `/home/jinno/ai-hub` が PYTHONPATH に入り `scripts` パッケージの解決先が変わるため、テストはクリーン環境で実行する）。pytest.ini の `addopts` は pytest-cov を要求するが、本hostの素のpythonには pytest-cov がないため、上記コマンドで `addopts` を上書きして検証する。

## 到達状態から逆算した段階

### GAA-P001 検証スイートの緑化と保守

- 利用者が得る成果: クリーンな環境で全テストが緑のまま保守できる。
- 必要な証拠: 失敗0件のpytest実行結果（[MS-001](../MILESTONES.md#ms-001-検証スイートの緑化と保守) の完了ゲート）。
- 未達原因: 失敗4件（`tests/test_generate_telemetry_report.py` 3件・`tests/test_calculate_acceptance_rate.py::TestCliInterface` 1件。実装側の原因）。
- 次の実行波に進む条件: 失敗0件の実行証拠。

### GAA-P002 採用状況の観測とフィードバック収集

- 利用者が得る成果: 導入状況が測定でき、フィードバックが次改善に使える。
- 必要な証拠: 対象repo別の導入状態とフィードバック記録（[MS-002](../MILESTONES.md#ms-002-採用状況の観測とフィードバック収集) の完了ゲート）。
- 未達原因・依存: 対象repoの導入判断がこのrepoの外にある（waiting）。
- 次の実行波に進む条件: 測定経路の整備と対象別観測の実施。

遠い段階（Phase 3後の新Action追加等）の実装詳細は、入力・必要性が確定した時に分割する。