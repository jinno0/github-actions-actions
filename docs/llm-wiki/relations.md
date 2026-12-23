# Repository relations
Repository: github-actions-actions

## github-actions-hub
- Status: confirmed
- Relationship: operator/operated boundary declared by this repo's constitution — github-actions-hub owns Runner setup, Action design policy, and usage references; this repo owns Composite Action implementation only
- Responsibility: this repo: Composite Actions implementation, per-Action tests, versioning; peer: runner management and design policy
- Canonical sources: github-actions-actions SYSTEM_CONSTITUTION.md「役割分担」
- Change rule: when the responsibility split changes, inspect SYSTEM_CONSTITUTION.md and instructions/*; cite the existing constitution section
- Evidence: github-actions-actions:SYSTEM_CONSTITUTION.md sha256:dec979adb0f778b75526dcb7f44439ada3656d4286ca2703fd9c7dc420e72825
- Follow-up: [ ] github-actions-hub: verify peer acknowledges the same boundary when its checkout is accessible

## github-actions-templates
- Status: confirmed
- Relationship: sibling scope boundary — github-actions-templates owns reusable workflow templates; this repo excludes workflow-level abstraction
- Responsibility: this repo: Composite Actions only; peer: workflow templates
- Canonical sources: github-actions-actions SYSTEM_CONSTITUTION.md「役割分担」
- Change rule: when composite vs workflow-template scope shifts, inspect SYSTEM_CONSTITUTION.md anti-goals
- Evidence: github-actions-actions:SYSTEM_CONSTITUTION.md sha256:dec979adb0f778b75526dcb7f44439ada3656d4286ca2703fd9c7dc420e72825

## tas_autopilot
- Status: confirmed
- Relationship: operator/operated — TAS dispatches bounded tasks to this checkout; this repo's planning spine is docs/GOAL_LONG_TERM.md → ORDER.md → docs/MILESTONES.md → docs/GOAL.md → docs/DOT.md
- Responsibility: peer: dispatch, admission, landing; this repo: plan canonicals and implementation
- Canonical sources: github-actions-actions docs/GOAL_LONG_TERM.md, ORDER.md, docs/MILESTONES.md, docs/GOAL.md, docs/DOT.md
- Change rule: when the doc spine layout changes, inspect ORDER.md and docs/GOAL.md link targets
- Evidence: github-actions-actions:ORDER.md sha256:36042895a3d8c9637ee19c1d0e26f6e5d6ee26f196478c2a9b1f2b9dbe5c708b
