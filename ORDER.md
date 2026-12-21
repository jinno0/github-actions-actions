# github-actions-actions — 短期計画

全体計画（長期計画）は [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)。本書は
短期計画として、全体計画のどの到達点へ進むか、直近の成果、順序、制約、Plan ID を示す。
Workの受入条件は [docs/MILESTONES.md](docs/MILESTONES.md) へリンクする。
作業開始・再開時には [docs/GOAL.md](docs/GOAL.md) の現行ゴールを照合する。

### 計画IDと事業参照

|Plan ID|計画ノード|事業参照|対象範囲|マイルストーン|
|---|---|---|---|---|
|L1|品質基盤の安定化|none|[docs/MILESTONES.md](docs/MILESTONES.md) MS-001 / [docs/GOAL.md](docs/GOAL.md) `Active Goal`・`Next Action`|MS-001|
|L2|組織導入と採用フィードバック|none|[docs/MILESTONES.md](docs/MILESTONES.md) MS-002|MS-002|
|L3|組織横断ロールアウト|none|[docs/MILESTONES.md](docs/MILESTONES.md) MS-003|MS-003|

事業参照は `none`（この Task Packet に `business_id` / `goal_id@revision` /
`business_activity_id` が提供されていない）。事業ゴールは上流の正本が所有し、
本 ORDER はリポ固有の出口条件と優先度だけを保持する。非公開の事業本文・IDは
追跡文書へ複製しない。
Plan ID は全体計画 [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md) の段階表
（L1〜L3）と一意に対応し、文言・commit・再試行で変更しない。
`Plan ID + 事業参照 + GOAL の Work ID + MILESTONES の状態と Plan Ref + DOT の対象ID`
が計画キーであり、HEAD・日付・説明文はキーに含めない。
再評価は、上流ID/承認状態の変化、所有者による目的・制約の変更、受入完了または失敗、
対象範囲内の新証拠、リンク欠落・重複の検出のいずれかに限る。それ以外は既存計画を
再利用し、影響する計画ノードと依存 Work だけを更新する。

## 現在の短期状況

- 進む到達点: L1（MS-001）。[docs/GOAL.md](docs/GOAL.md) の `Next Action` が指す
  ready Work（WP-01）は、時刻依存で失敗している4件のテスト修正。
  L2（MS-002）はパイロット導入先の選定・実運用という外部依存で待機中。L3（MS-003）は L2 後。
- 直近の成果と受入区分: [全体計画の現在地](docs/GOAL_LONG_TERM.md#全体構造と現在地) を参照。
  新しい観測があれば全体計画側だけを更新し、本書で複製しない。
- 順序と制約: 作業カードと WP 状態は [docs/MILESTONES.md](docs/MILESTONES.md)、
  専任ワーカーの自己ループ指示書は [docs/DOT_WORKER_INSTRUCTIONS.md](docs/DOT_WORKER_INSTRUCTIONS.md)。
  LOOP.md の禁止事項（push/deploy/秘密の取り扱い・1 run 1改善）を越えない。
  ready Work を捏造せず、待機根拠を保つ。
