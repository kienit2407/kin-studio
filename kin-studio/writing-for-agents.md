# Writing for agents

Use for any document an agent reads: a skill, `AGENTS.md`, or a doc behind a pointer. The goal is a predictable process: the same path every run. `../kin-skill-creator/SKILL.md` owns overlap and budget.

## Context pointers

A **context pointer** is a line in context that names outside material and says when to reach it, such as a skill description or an `AGENTS.md` line naming a doc. Its wording decides how reliably the agent reaches the material. If must-have material is missed, sharpen the pointer first; inline the material only if that fails.

A pointer names the material and its **branches**, the distinct cases that trigger it.

- Put the leading word first.
- Write one trigger per branch. Synonyms for one branch are one branch.
- Cut identity the body already carries.

## The two loads

- **Context load**: always-loaded text costs tokens and attention every turn, whether it fires or not.
- **Cognitive load**: the human remembers which documents exist and when to use each. Spend it only where human judgement matters.

Material behind a pointer costs only the pointer's line.

## Information hierarchy

A document holds **steps** (ordered actions) and **reference** (rules read on demand), in any mix. Rank each piece by how soon the agent needs it:

1. **In-file step**: what the agent does, in order.
2. **In-file reference**: read on demand.
3. **Disclosed reference**: a separate file behind a pointer.

- **Progressive disclosure**: inline what every branch needs; move behind a pointer what only some branches reach. Reference left between steps buries them.
- **Co-location**: keep a concept's definition, rules, and caveats under one heading.
- **Sprawl**: a file too long even when every line is live thins attention. Disclose reference, or split by branch or sequence.

## Steps and completion criteria

Every step ends on a **completion criterion**, the condition that says it is done.

- **Clarity**: a vague bound ("understanding reached") invites **premature completion**, as visible later steps pull attention forward. Sharpen the bound first. Only if it stays fuzzy and you see the rush, split the sequence across a real context boundary (a hand-off or a subagent); an inline call hides nothing.
- **Demand**: "every modified model accounted for" forces more legwork than "produce a change list". Demand binds reference too: "every rule applied".

The strongest criteria are checkable and exhaustive.

## When to split

- **By sequence**: when later steps tempt the agent to rush the current one.
- **By invocation**: see Skill mechanics.

## Leading words

A **leading word** is a compact concept the model already knows (_fog of war_, _tracer bullets_). Repeat the word, never the sentence. A coined word must be defined and recruits no priors. Collapse restatements: "fast, deterministic, low-overhead" becomes _tight_; "a loop you believe in" becomes _red_.

State the target behaviour ("write one-line comments"); a prohibition makes the banned behaviour more available. Keep a prohibition only as a hard guardrail, paired with the target.

## Pruning

- **Cache**: restate the environment (scripts, config, layout, `--help`) only when the lookup is expensive. Write what looking cannot find: the convention, the reason, the gotcha.
- **Relevance**: cut exposition and stale lines before they become **sediment**.
- **No-ops**: delete any sentence the model already obeys by default. A weak word (_be thorough_) is a no-op too; use a stronger one (_relentless_).

## Skill mechanics

Antigravity discovers a skill through `name` and `description` YAML frontmatter and reads the body when applicable or explicitly invoked as `/<skill-name>`. Keep trigger branches in the description and the essential workflow in the body. Do not assume another platform's invocation flags control discovery or hide a skill from context.

If a capability should be used only on explicit request, state that scope in its description and instructions and verify the behavior in the target Antigravity version. References shared by two skills belong in a plain file both point to. A router can name each sibling skill and when to read it; keep relative links valid within the installed collection.

Use the documented target-version manifest fields, valid YAML and folder-matching names. Global workflow and engineering skills belong in `~/.agents/skills/`; project-specific UI/design/stack skills belong in `.agents/skills/`. The repository README explains native discovery paths and compatibility links. Do not install duplicates across scopes.
