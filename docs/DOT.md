# DOT.md — worker guidance

1 dispatch = 1 bounded work item. Start from [GOAL.md](GOAL.md) `## Next Action`
and execute only the linked `### Work` entry in [MILESTONES.md](MILESTONES.md).
Roles and rules: [AGENTS.md](../AGENTS.md). Bounded-run rules: [LOOP.md](../LOOP.md).
Long-term plan: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md) and [.concept/charter.yml](../.concept/charter.yml).
Purpose: [PURPOSE.md](../PURPOSE.md). Short-term order: [ORDER.md](../ORDER.md).

## Scope

- One smallest complete change per run; keep blast radius minimal (LOOP.md の
  実行単位: pytest 失敗 → TODO/FIXME → README/docs と実装の不一致の順で先頭1件)。
- Action の標準構成（`actions/{name}/action.yml` + `templates/`、
  `examples/{name}-example.yml`、`instructions/{name}.md`）は AGENTS.md の
  「Action構造標準」に従う。プロンプト文は templates に切り出し、heredoc は使わない。
- Do not widen scope, authority, or deployment permissions beyond the Work entry.
- Current target Work ID: `verify-review-metrics-baseline` — the ready Work linked
  from GOAL.md `## Next Action`; keep this line in sync when the pointer moves.

## Commands

```sh
pytest    # repository test suite (pytest.ini; --cov-fail-under=70)
python3 -c "import yaml; yaml.safe_load(open('actions/<name>/action.yml'))"   # YAML syntax check
```

action 単位の構造チェック一式は AGENTS.md「ローカルでのテスト」を参照する。

## Verification

- Run `pytest`（または Work の `Acceptance:` が指定する focused test）し、
  commit・コマンド・結果を milestone の Evidence に記録する。
- `actions/` 配下や examples の変更は `.github/workflows/test-all-actions.yml`
  の Dry Run が PR で検証する。exit 0 だけを受入証拠にしない。

## Safety boundaries

- No deploy, release, or external send; no direct push to the default branch;
  one commit per run; no force-push（LOOP.md 出力規約）。
- The `commit-msg` hook delegates to `tools/commit_guard.py` with rules in
  `COMMIT_GUARD.json`; keep the listed entrypoints and the canonical
  GOAL/MILESTONES pair tracked.
- Keep the checkout clean for the next worker: commit or quarantine every path
  you touch.

## Handoff

Leave the ready pointer truthful: if the Work completes, update its Status and
evidence and keep exactly one `Status: ready` Work linked from GOAL.md
`## Next Action`; if blocked, record the concrete blocker in the milestone.
