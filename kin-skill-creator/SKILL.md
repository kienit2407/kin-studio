---
name: kin-skill-creator
description: Use when adding, splitting, renaming, or editing an agent skill.
---

# Kin skill creator

A skill is a general framework: steps that fit any area, with the area-specific parts kept in a table or in a domain skill.

## Steps

1. **Check overlap.** List the skills folder that holds this skill. If a rule already lives in another skill, point to that skill and do not copy the rule. Done when no rule appears in two skills.
2. **Write the framework.** Follow `../kin-studio/writing-for-agents.md`. Give each step a done condition and name the output shape. Put area-specific parts in a table where each area is one row (probe, tolerance, hand-off skill), so a new area is a new row and not a rewrite. Keep domain details in the domain skill, such as a speed skill for one runtime. Create `<name>/SKILL.md` in that skills folder with `name` and `description` frontmatter, standalone in its own folder. Done when every step has a done condition and the area-specific parts are rows.
3. **Link it.** Add a "situation → **name**" line to the router, `kin-studio`. Point to sibling skills at `../<name>/SKILL.md`. A skill that starts agents ships a short `worker.md` with the rules every agent follows, and each brief opens with `Read <path>/worker.md before anything else.`. Done when the router line and every `../<name>/SKILL.md` link resolve.
4. **Register it.** Keep shared workflow and engineering skills in Global (`~/.agents/skills/`), and project-specific UI/design/stack skills in Project (`.agents/skills/`). Some installations expose `~/.gemini/antigravity/skills/`; check actual discovery before choosing a path. Never install the same skill in both scopes. Stage the skill in the chosen scope only when installation is authorized, and add the name to any skill list the repo tests. If the repo's `AGENTS.md` names its own registration steps, follow them. Done when discovery is checked in the authorized target scope and the repository skill checks pass, or when a local-only change is ready for installation.
5. **Check the budget.** Run it after step 4. A simple check of words and lines only.
   - **Load cost.** The description says when to use the skill and nothing else, in at most 40 words (`sed -n 's/^description: //p' SKILL.md | wc -w`). The body has at most 600 words and 80 lines (`awk '/^---$/{f++; next} f>=2' SKILL.md | wc -w`, and the same `awk` piped into `wc -l` for lines). Move rare detail to a side file. Cut duplicated rules and restating examples.
   - **Run cost.** No benchmark runs. Cut duplicated rules, restating examples, and steps that never change the result.

   Done when both word counts and the line count are within budget and the body names its output shape.
6. **Verify it** under `kin-studio`, using the saved Work, Review and Grade roles from `../kin-studio/models.md` with no hidden tier override. Run scripts and structural checks yourself; request an independent behavioral check for substantial skill changes through `delegate`. Keep reviewers read-only. For a local-only request, report readiness, evidence and limitations; publish or merge only when authorized. Done when the applicable checks are executed and any missing runtime or independent verification is explicit.

## Report

Report what changed, which skills point to it, both word counts, and the review and test results, in a few lines.
