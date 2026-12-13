---
name: deep-question
description: Use when a question needs judgement across trade-offs, such as design, why, should we, compare, review, plan, or root cause, and not a lookup or small edit. The main thread gathers with a worker, then an advisor concludes.
---

# Deep question

A shallow answer is a draft that rests on guesses. For a high-load question, gather first with the configured Work role, then let an independent advisor on the Review role judge the evidence. Output: an answer that follows the advisor and labels each claim measured, inferred, or guess. Done when step 6 is sent.

Run this only in the main thread. A subagent never starts it.

## Steps

1. **Triage.** Say `deep` when any of these holds, else `light` and answer directly:
   - the answer depends on trade-offs between options
   - the cause is unknown across more than 2 files
   - the choice is costly to reverse
   - your first draft rests on guesses

   `quick` from the user means `light`. Done when one line names the verdict and the signal.
2. **Plan.** List the questions to answer, the paths or sources for each, and when each is answered. Done when it fits 8 lines.
3. **Worker.** Start a worker through `../delegate/SKILL.md` on the work row that `../kin-studio/models.md` names for `deep-question`. It gathers and never concludes. It writes a report file with one row per question: answer, evidence as `file:line`, status measured, inferred, or unknown. Suggested initial bounds: 30 tool calls and 500 words; adjust to the task and report coverage gaps. Done when the report path exists and every row has a status.
4. **Coverage.** Compare the report with the plan. For each gap, give the worker one fresh follow-up with the list of gaps. Mark what stays open as unknown. Done when every question is answered or unknown.
5. **Advisor.** Start a read-only advisor on the review row named there, following fresh advisor dispatch in `../delegate/SKILL.md`. Give the question, the plan, the report path, and the constraints. Give no hypothesis of your own. The advisor may open up to 5 files to check claims and answers in 350 words: recommendation, why, what would change it, what is missing. If something is missing, give the worker and advisor one fresh follow-up each. Done when it names a recommendation.
6. **Answer.** Follow the advisor. Where you disagree, say so with evidence. Write it by `../write-for-human/SKILL.md`. Done when each claim carries its label.

## Follow-ups and cost

Resolve Work and Review automatically through the saved config; do not assume another skill selected a model. Each independent advisor starts a fresh `agy -p` process through `delegate`. A follow-up receives the rubric, earlier report path and unresolved questions in a self-contained prompt. No vendor-specific cache lifetime or pricing assumption applies. Avoid repeating work already supported by evidence.

## Measure

The limits above are starting defaults, not measured Antigravity benchmarks. Capture completed authorized fresh runs using `agy -p "<task>" --model <resolved-model> --output-format json > /private/path/run.json`. Then run `python3 -I <this folder>/measure.py /private/path/run1.json /private/path/run2.json` for percentiles of duration, report words and total tokens. These are per-run totals, not peak context or tool-call counts. Missing or failed envelopes are errors, never fabricated samples.
