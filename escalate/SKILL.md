---
name: escalate
description: Stop a stalled fix loop, challenge the cause with a fresh Antigravity advisor, and choose a smaller justified fix or ask for boost.
---

# Escalate at the cause

Stop editing immediately when the same gate fails after two fix rounds, a hypothesis repeats without new evidence, or a third attempt fails. Also seek advice before changing behavior outside the request, compensating downstream for a known cause, or adding another mechanism for the same problem. A large task alone is not a trigger.

1. **Pin the ask.** Quote the requested change and list behavior outside scope. Existing user approval still applies; ask only for a new behavior change outside that authorization.
2. **Summarize the cause.** Name the first failing point and evidence, or say `unknown`. List each failed hypothesis, attempted fix, observed result, shared premise and an observation that could disprove it. Do not run another speculative edit while this is unresolved.
3. **Find smaller fixes.** Consider removing the faulty change, correcting ordering, reusing an existing signal, or narrowing the case. List candidate files and why each removes the cause. Include every mechanism already added and what could be deleted.
4. **Resolve and dispatch.** Read `../kin-studio/models.md` and resolve the active project/global config automatically:

   ```sh
   ESCALATION_MODEL=$(python3 /absolute/path/to/kin-studio/config.py resolve escalate) || exit
   TASK_PROMPT=$(cat /absolute/path/to/escalation-brief.txt) || exit
   agy -p "$TASK_PROMPT" --model "$ESCALATION_MODEL"
   ```

   This resolves to `gemini-4-neon-high`, or `gemini-4-carbon-high` for `heavy` under the Ultra policy. Follow `../delegate/SKILL.md`: fresh context, read-only advisor, full ask, root-cause evidence, failed hypotheses, files/diff and exact rubric. Ask for the smallest cause-level fix, assumptions to falsify, and what to remove. Do not invent stronger IDs or silently change mode.
5. **Choose once.** Run the advisor's distinguishing observation before adopting a fix. If evidence supports one new route, try that route once and verify. If unavailable, still unresolved or unsuccessful, stop and report the evidence and recommendation; ask the user to invoke Antigravity's `/boost` for deeper reasoning. Do not loop on unchanged conditions or claim an unavailable advisor ran.

Output: cause or unknown, failed hypotheses, advisor model/result or `/boost` next step, chosen fix and verification status. An independent review cannot be replaced by the author's own verdict.
