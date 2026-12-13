---
name: delegate
description: Dispatch a bounded Antigravity headless task, independent review or grading pass with a saved role model, and verify its result.
---

# Delegate with agy

## Operating rules

1. **Independent Review / Grading / Clean-Context Subtask.** Run `agy -p "<self-contained task/review prompt including target files or git diff and exact rubric>" --model <resolved-model>` in a terminal. Resolve Work for implementation or testing, Review for independent review, and Grade for judging test evidence. Each independent pass starts a new process without `--continue` or `--conversation`, so it has no author conversation history. A fresh context still sees workspace files: supply raw requirements and evidence rather than the author's preferred conclusion.
2. **Large Parallel Multi-Module Work.** Suggest or coordinate Antigravity's `/swarm` or Orchestrator mode when independent modules justify it. Give each writer disjoint files or its own worktree, track dependencies, and resolve role models from the same config. Do not assume the headless role mapping automatically changes native Orchestrator settings; configure supported seats explicitly or use headless tasks. Keep the author separate from reviewer and grader.
3. **Trivial 1–2 File Edits.** Skip a headless session when the change is low risk. Inspect `git diff`, run relevant checks directly, and report them as direct verification. Security, workflow, skill behavior or independent-review requirements still need the relevant gate; never label self-verification an independent verdict.

## Resolve and launch

Find the installed sibling `../kin-studio/config.py`, resolve its absolute path, and run from the target repository:

```sh
ROLE_MODEL=$(python3 /absolute/path/to/kin-studio/config.py resolve review) || exit
TASK_PROMPT=$(cat /absolute/path/to/review-brief.txt) || exit
agy -p "$TASK_PROMPT" --model "$ROLE_MODEL"
```

Use `resolve work` or `resolve grade` for those roles. Config precedence and failures are defined in `../kin-studio/models.md`. Read it automatically before each dispatch; fail on invalid config or unavailable model rather than choosing another silently. Check `agy models` for availability before the first launch.

The prompt starts `Read <absolute installed kin-studio path>/worker.md before anything else.` Include the project/worktree path, role, selected mode and mappings, task, scope, target files or diff path and base/head identity, exact acceptance rubric, required checks, protected state and expected report path. For reviewers and graders, state read-only, no edits, no commits, and require evidence for every finding. Enforce read-only tooling or use an isolated checkout when the harness supports it; a prompt alone is not a filesystem permission boundary.

## Accept the result

Capture exit status and actual model information. Inspect the diff and run relevant checks yourself. A successful process or report alone is not proof of correctness. A missing CLI, authentication failure or unavailable model blocks independent verification; continue authorized local work and say what remains unverified.

A follow-up gets the original rubric, delta and earlier evidence in a new self-contained prompt. Never reuse the author's session for review. Avoid concurrent writers and stop only processes you started. Commit, push, PR posting and merge remain subject to the user's scope and `../kin-studio/workflow.md`.
