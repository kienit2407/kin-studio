# Kin studio workflow

## Scope and model resolution

Read repository instructions and the latest user request. Preserve unrelated edits. Work on a task branch. Local editing, committing, pushing, posting a review, opening a PR and merging are separate actions: perform only those authorized by the task. Do not force a PR or external comment for a local-only request.

Read `models.md` and run the installed `config.py show` from the target project before planning or dispatch. Project config overrides global config; without either, use `budget`. Resolve Work, Review and Grade for every new process. A setup change affects future launches only. A malformed config or unavailable required model is a visible failure, never a silent fallback.

## 1. Plan

Trace the affected subsystem and read the named files, logs and domain docs. Identify the requested behavior, constraints and acceptance checks. Use native Antigravity `/plan` for substantial planning. If the user already supplied an approved implementation plan, retain it and resolve only material gaps.

Choose a playbook: [feature](./playbooks/feature.md), [refactoring](./playbooks/refactoring.md), or [multi-phase plan](./playbooks/multi-phase-plan.md). For large work, use `foresee`; for data deletion, access, money, migrations, secrets, external input, concurrency or release, run `production-gaps`. A plan-only request ends with a reviewable plan.

A brief quotes applicable rules from `AGENTS.md`, lists complete check commands and target paths, and defines measurable success. Do not invent an owner's size rule. A task-specific assumption is labeled as such.

## 2. Build

Implement the approved scope in small coherent steps. Follow `fix-loop` for new mechanisms and `escalate` when a cause remains disputed or a loop stalls. Use `delegate` on the resolved Work model for bounded implementation. Trivial low-risk 1–2 file edits can be done and checked directly.

For independent modules, suggest `/swarm` or Orchestrator; isolate writers by files or worktrees. A coordinator still checks every resulting diff. Preserve public behavior during a refactor and keep a characterization test or equivalent evidence where behavior could change. Do not force meaningless tests for prose-only edits.

## 3. Prove

Run checks cheapest first:

1. A real-target probe that could disprove the requested outcome, where relevant.
2. Relevant build, lint, unit and integration checks.
3. `probe-issue` for runtime behavior; investigate anomalies before claiming success.
4. `real-test`: exercise the artifact the user actually loads, with a fresh tester using Work and a separate Grade process for substantial changes. Isolate user state using explicit temporary config/data paths. A trivial low-risk change may use direct checks, clearly labeled as direct verification.

For web UI, use Antigravity `/browser` on the actual running app. Exercise navigation and interactions plus applicable loading, empty, error, rollback and responsive states; capture evidence. A screenshot alone does not prove the interaction. If browser access is unavailable, report what could and could not be verified.

Record the tested branch/head and, for uncommitted work, the exact diff/artifact identity. Never attach a current-head PASS to a different build or untested delta. For an external merge gate, use a committed head. An absent CLI or independent verifier yields `best-effort`, not an invented independent PASS.

## 4. Review

For a trivial low-risk 1–2 file edit with no independent review request or required project gate, inspect the diff and relevant checks directly, label this direct verification, and skip headless Review. Otherwise start a fresh `agy -p` process on the configured Review model through `delegate`. Provide requirements, base/head identity, all relevant diff/files, exact rubric and test evidence, without carrying the author's session. Review design, correctness, security and regressions where applicable. Use `security-check` for access, secrets, dependencies and untrusted input.

Ask for one complete findings pass. A **blocker** is wrong behavior, lost or leaked data, a failed acceptance check, a contradiction or an unproven material risk; everything else is a **nit**. Each finding names a file/line, evidence, impact and fix. Re-check the delta in a fresh self-contained follow-up. Rerun the checks whose behavior changed.

After two failed fix rounds, stop immediately and follow `escalate`: summarize the cause and failed hypotheses, obtain one fresh advisor or ask the user to invoke `/boost`. Try only a justified new route once. If it fails or no route is supported, report blocked; never continue patching under unchanged conditions.

## 5. Merge or hand back

For local-only work, inspect `git diff --check`, the final diff and `git status --short`; report files, checks and exact commit/push instructions. Intended uncommitted changes mean ready to commit, not a clean worktree.

When PR work is authorized, include the goal, behavior, verification and limitations using [pr-body.md](./pr-body.md). Post test/grading or review comments only when that external write is authorized. A merge requires current-head independent Review with no blockers and Grade PASS from real evidence, plus the project's checks. An unavailable required reviewer blocks merge. A user asking to merge starts these gates; it does not waive them.

After an authorized merge, confirm the server state and head (for example `gh pr view <n> --json state,headRefOid`). Update a clean local main with a fast-forward only. If local files or diverging commits prevent it, preserve them and report; never reset user changes to force a match. Remove only task-owned worktrees/branches that are clean and no longer needed. Do not install global skills unless that action was requested.

## References

- Conflicts: [merge-conflicts.md](./merge-conflicts.md).
- Review axes: [review-axes.md](./review-axes.md).
- Module design: [design-vocab.md](./design-vocab.md).
- Domain glossary and ADRs: [domain-docs.md](./domain-docs.md).
- Communication and principles: [style.md](./style.md), [principles.md](./principles.md).
- Skill and instruction writing: [writing-for-agents.md](./writing-for-agents.md).
