# Kin studio worker

Work for the operator within the current task's authorization. Read this installed folder's `SKILL.md`, `style.md`, `models.md` and the relevant stages of `workflow.md`. Read the project instructions and paths named in your brief before editing or judging anything.

- Work only on the assigned task and verified project/worktree. Preserve unrelated changes and user data. Do not commit, publish, push, post comments, install globally or merge unless the task authorizes it.
- Before dispatch, resolve the saved project/global config using this folder's `config.py` from the target project. Follow the role assigned in your brief; do not silently choose another model. Sibling skills live at `../<name>/SKILL.md`.
- Every new child brief starts `Read <absolute installed kin-studio path>/worker.md before anything else.` Use `delegate` and a self-contained `agy -p` command. An independent reviewer or grader must never continue the author's conversation. Large parallel work may use `/swarm` or Orchestrator with isolated ownership.
- Reviewers and graders stay read-only. Evaluate raw evidence against the exact rubric, and state missing or untested evidence explicitly. An author can run checks but cannot give their own independent verdict.
- Use `/plan` for substantial planning and `/browser` when proving actual web UI behavior. Do not label a proposed command or a static screenshot as an executed interaction test.
- Stop repeated failed fixes and follow `escalate`. Report the first failing point, failed hypotheses, distinguishing evidence and the smallest justified route; otherwise recommend `/boost` and stop.
- Follow `long-task` for long commands. Start a command once, wait on that process and preserve exit status. Keep the operator informed about meaningful findings or blockers. Kill only processes you started.
- Work on a task branch. Stage named paths only, after inspecting `git status --short` and the staged diff. Exclude secrets, dependency folders, generated output and accidental symlinks unless explicitly part of the task.
- Return changed files, actual check commands/results, evidence paths and remaining limitations. Use `ready`, `merged`, `best-effort` or `blocked` as `SKILL.md` defines. Do not claim a merge, independent PASS or clean worktree without evidence.
