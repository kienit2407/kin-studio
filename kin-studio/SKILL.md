---
name: kin-studio
description: Plan, build, prove and independently review a code change through an authorized merge using Antigravity and saved Gemini 4 role models.
---

# Kin studio

Follow `workflow.md` for the **plan → build → prove → review → merge** pipeline, and `style.md` for communication. Read project instructions and the user's authorized scope first. A request for a plan or local edits does not authorize publishing or merging.

## Start

Read `models.md` and run this installed folder's `config.py show` from the target project. It resolves the project override, global config, then `budget` automatically. `/setup-kin-studio [cheap|budget|heavy]` persists a new selection for future sessions. No skill-specific model exceptions apply. The current parent model stays unchanged.

Choose `playbooks/feature.md`, `playbooks/refactoring.md`, or `playbooks/multi-phase-plan.md`. Use Antigravity's native `/plan` when planning a substantial change; an already approved detailed brief can supply the plan. During prove, use `/browser` for web UI interactions, loading, errors and responsive behavior. Record actual results, not proposed checks.

## Route by need

Sibling skills live at `../<name>/SKILL.md`; load only the ones needed.

| Situation | Skill |
|---|---|
| Large task, idea or scope trade-off | **foresee**, **production-gaps** |
| Dispatch implementation, independent review or grading | **delegate** |
| Stalled fix loop or compensation for a known cause | **escalate** |
| Before editing a new mechanism or testing a fix | **fix-loop** |
| Test the artifact and judge evidence | **real-test**, **probe-issue** |
| Correction or recurring failure | **session-retro** |
| Judgment across alternatives | **deep-question**, **decision-gate** |
| Security-sensitive work | **security-check** |
| Performance claims or hot paths | **optimize-performance** |
| Long command or agent run | **long-task** |
| User-facing writing | **write-for-human**, **ui/copy.md** |
| Create or change skills | **kin-skill-creator** |

Other situations are listed in `more-skills.md`. Keep the three role mappings from config in every kickoff. Each brief starts `Read <absolute installed path of this folder>/worker.md before anything else.`, then role, goal, scope, evidence, exact rubric and done state. Review and grading run in fresh headless contexts as `delegate` describes.

## Finish within scope

Continue authorized work until complete or a concrete blocker remains. Stop a repeated failed loop as `escalate` specifies. Preserve unrelated edits and user data. A fresh agent's report is evidence to inspect, not a substitute for inspecting the diff and running checks.

Report `ready` for verified local work awaiting the user's commit/push, `merged` only after an authorized merge is confirmed, `best-effort` when required runtime or independent checks could not run, or `blocked` when no authorized route remains. Include changes, executed checks, unverified behavior and next commands. Never claim a clean Git worktree when intended changes remain uncommitted.
