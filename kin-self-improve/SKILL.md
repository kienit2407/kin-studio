---
name: kin-self-improve
description: Audit skill usage and recurring user corrections from explicitly supplied Antigravity headless exports, then propose focused improvements.
---

# Kin self-improve

Find where skills fail and propose one fix at the owner of each recurring issue. Output: skill, uses, inferred correction themes, proposed fix and status. Only implement the improvements the user requests or confirms.

1. **Collect scoped evidence.** Use user-supplied exports for this project. Do not guess private transcript storage paths or scan other projects. Capture future runs using `agy -p "<task>" --model <resolved-model> --output-format stream-json > /private/path/run.jsonl`. This starts real work; collect only runs authorized by the task. Keep one fresh run per export file.
2. **Run the script.** `python3 -I <this folder>/skill_usage.py /private/path/exports --project-root /absolute/project --days 7 --corrections`. Use `--json` for structured output, and repeat `--skills-root /absolute/path` for additional explicit skill collections. By default it discovers global `~/.agents/skills/`, the compatibility path `~/.gemini/antigravity/skills/`, current native `~/.gemini/config/skills/` and project-local `.agents/skills/`.
3. **Judge coverage.** Counts cover only supplied exports. Usage comes from completed tool parameters naming `SKILL.md`, or known slash commands in exported input events; tool outputs and response prose are excluded. Repeated updates for one tool step count once. Missing timestamps use file modification time. Missing data is unknown, never proof of non-use. Malformed or unsupported records are reported.
4. **Look for recurring issues.** Corrections require explicit `{"event":"user","message":{"content":"..."}}` input records from a captured input stream; standard output-only exports do not contain the user's full text. Heuristics cover Vietnamese and English and can misattribute a correction to a skill. Do not invent correction data or benchmark claims. Snippets are printed only with `--corrections`; keep them private.
5. **Propose at the owner.** Compare repeated themes across skills and use `../session-retro/SKILL.md` to classify causes. Propose one focused correction in the owning framework instead of duplicating rules. Wait for confirmation when the user requested an audit only; existing authorization to implement specific fixes still applies.
6. **Implement and verify.** Use `../kin-skill-creator/SKILL.md` in the selected scope: shared engineering/workflow skills in Global, project-specific UI/design/stack skills in Project. Reassess later with comparable exports; label coverage differences and inferred improvements.

No cache or internal transcript database is required. Empty or unsupported input cannot establish that installed skills are unused. Report changes, evidence, coverage limitations and the absolute paths changed.
