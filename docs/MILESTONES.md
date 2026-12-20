# github-actions-actions — マイルストーンと小作業

計画基準: 2026-12-21 (Asia/Tokyo) / 01227b1eb13e27e30d99e7da4999218c832c4e08。
長期方針: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。実装・受入正本: `tests/`, `scripts/`（pytest のみ）。
専任ワーカー: [DOT.md](DOT.md)。
状態はこの基準時点の観測であり、実行時に main/PR/run から再確認する。

## 構造と実行する範囲

対象はテスト・計測スクリプト層（`tests/`, `scripts/`）のみ。Action 本体（`actions/`）とCI設定（`.github/workflows/`）は本実行波では変更しない。実行・着地の規約は根部屋の `LOOP.md`（1 run = 1 改善、検証 `python3 -m pytest -q`、push/merge 禁止）が正本。

## Plan ID と Work ID

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|PLAN-GAA-STABILIZE-001|[GOAL_LONG_TERM.md 段階2: テスト基盤の安定化](GOAL_LONG_TERM.md)|W-TS-001, W-TS-002, W-TS-003|

## マイルストーン

|ID|利用者が得る能力・成果|対象WP|完了ゲート|標準作業枠|
|---|---|---|---|---|
|M1|main ブランチで品質計測コードの変更を安全に検証できる（テストスイート全グリーン）|W-TS-001, W-TS-002, W-TS-003|`python3 -m pytest -q -o addopts=""`（pytest-cov 未導入環境）と素の `python3 -m pytest -q`（導入環境）のいずれかで失敗0・収集エラー0|各約30分、計3枠|

依存グラフ: W-TS-001 / W-TS-002 / W-TS-003 は互いに独立（並行可能）。ただし LOOP.md の「1 run = 1 改善」に従い、1回の実行では1 Work のみ着手する。
独立して進められる作業: 3 Work とも read/write 競合なし（触るファイルが異なる）。3枠×約30分は標準枠の単純和であり、暦時間保証ではない。

## 作業カード

### W-TS-001
Status: ready
Task: tests/test_generate_telemetry_report.py の TestFilterEventsByPeriod::test_filter_by_recent_days と test_filter_handles_invalid_timestamps の2失敗を、フィクスチャが暗黙に「今日=2026-02-04」とみなす日付固定前提を取り除き（datetime.now(UTC) 基準の相対日付を生成する等、時間経過で陳腐化しない形へ）修正して通す。
Acceptance: `python3 -m pytest -q -o addopts="" tests/test_generate_telemetry_report.py` が失敗0で完了し、`python3 -m pytest -q -o addopts=""` の全体結果が 463 passed / 2 skipped / 4 failed → 2 failed に減ること（本Work分の2失敗のみ解消、他テストを壊さない）。

### W-TS-001 詳細

- **主旨**: 品質計測の土台であるテレメトリ集計の回帰検証を、日付によらず常に実行できるようにする。
- Plan Ref: PLAN-GAA-STABILIZE-001
- **ゴール・成果物**: `tests/test_generate_telemetry_report.py` の時間依存フィクスチャ修正（実装 `scripts/generate_telemetry_report.py` の filter_events_by_period は現行仕様どおり動いており、まずテスト側を直す。実装側の仕様判断が必要ならその場で根拠を残す）。
- **入力・対象**: `tests/test_generate_telemetry_report.py`（該当2メソッドと共通フィクスチャ）、`scripts/generate_telemetry_report.py`（読み込みのみ）。
- **必要検証・証拠**: 上記 Acceptance の pytest 実行結果。
- **依存・着手条件**: なし。LOOP.md 候補順序 1（pytest の失敗）。
- **担当・変更範囲**: テストファイルのみ。`scripts/` 変更は実装の不具合が判明した場合に最小限。
- **待ち・失敗・再開**: 失敗時は原因を commit message に残し、同一原因3回で保留して W-TS-002 へ移る。
- **条件付き不要の判定**: 該当2テストが他の変更で既に通っている場合は not_needed とし証拠（pytest 出力）を残す。

### W-TS-002
Status: ready
Task: tests/test_calculate_acceptance_rate.py::TestCliInterface::test_main_with_sample_data の1失敗を、サンプルデータの timestamp が 2026-02-03 固定で期間フィルタに掛からなくなった陳腐化を、現在日時に対する相対値へ直して通す。
Acceptance: `python3 -m pytest -q -o addopts="" tests/test_calculate_acceptance_rate.py` が失敗0で完了し、全体実行の失敗数が3→2に減ること（他テストを壊さない）。

### W-TS-002 詳細

- **主旨**: Acceptance Rate（PURPOSE.md の成功条件）算出CLIの回帰検証を恒常化する。
- Plan Ref: PLAN-GAA-STABILIZE-001
- **ゴール・成果物**: `tests/test_calculate_acceptance_rate.py` のフィクスチャ修正。
- **入力・対象**: 同ファイルの当該テスト、`scripts/calculate_acceptance_rate.py`（読み込みのみ）。
- **必要検証・証拠**: 上記 Acceptance の pytest 実行結果。
- **依存・着手条件**: なし（W-TS-001 と独立）。
- **担当・変更範囲**: テストファイルのみ。
- **待ち・失敗・再開**: 同一原因3回で保留し W-TS-003 へ。
- **条件付き不要の判定**: 既に通っている場合は not_needed とし pytest 出力を残す。

### W-TS-003
Status: ready
Task: tests/scripts/test_generate_review_quality_dashboard.py が `ModuleNotFoundError: No module named 'scripts.generate_review_quality_dashboard'` で収集エラーになる原因（scripts/ ディレクトリに __init__.py がなくパッケージとして import できない）を解消し、同ファイルのテストが収集・実行されるようにする。既存の他テスト（sys.path 経由等）への影響を確認する。
Acceptance: `python3 -m pytest -q -o addopts="" --collect-only` で error 0 となり、`python3 -m pytest -q -o addopts=""` 全体で「4 failed, 463 passed, 2 skipped」の観測時点から新たな失敗を増やさず、tests/scripts/ 配下が実行されること。

### W-TS-003 詳細

- **主旨**: review quality dashboard スクリプトのテストを実行可能にし、品質計測網の穴を塞ぐ。
- Plan Ref: PLAN-GAA-STABILIZE-001
- **ゴール・成果物**: 収集エラーの解消（`scripts/__init__.py` 追加または既存の path 解決方式に合わせた import 修正。repo既存方式を確認して従う）。
- **入力・対象**: `tests/scripts/test_generate_review_quality_dashboard.py`、`scripts/`。
- **必要検証・証拠**: 上記 Acceptance の collect-only と全体 pytest の結果。
- **依存・着手条件**: なし（W-TS-001/W-TS-002 と独立）。
- **担当・変更範囲**: `scripts/__init__.py`（新規）または該当テストの import 部。
- **待ち・失敗・再開**: 同一原因3回で保留。
- **条件付き不要の判定**: 収集エラーが他の変更で解消済みなら not_needed とし証拠を残す。

## 完了と再計画

- 1WPは1振る舞い・1課題・1境界。テスト修正WPは該当テストのグリーン化が完了ゲート。
- pending/ready/in_progress/waiting/done/not_needed を区別する。done には Acceptance の検証出力が要る。
- 条件付き前段が not_needed の場合の後段経路: 各Workの「条件付き不要の判定」に従い、独立Workはそのまま実行する（依存なし）。
- 実行時刻・commit/hash・pytest結果は実行元から取得する。欠測を成功で埋めない。
- 追加修正片は親WPに束縛する。無関係なbacklogを増やさない。
- 現在の実行波の終了条件: M1 の完了ゲート（全グリーン）を満たすか、3 Work すべてが done/not_needed/保留済みと判定されたら、GOAL_LONG_TERM.md 段階3（導入とフィードバック収集）の再計画へ移る。
