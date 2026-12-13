# Gemini 4 model modes

Three roles: **Work** implements, researches and tests; **Review** independently reviews and advises; **Grade** judges test evidence against acceptance criteria. The author never grades their own work. Thinking levels are included in the CLI model slug.

| Mode | Work | Review | Grade |
|---|---|---|---|
| `cheap` — small edits, lowest intended quota usage | `gemini-4-hydrogen-medium` | `gemini-4-neon-high` | `gemini-4-hydrogen-high` |
| `budget` — default, everyday work on Google AI Pro or Ultra | `gemini-4-neon-medium` | `gemini-4-neon-high` | `gemini-4-hydrogen-high` |
| `heavy` — architecture and hard tasks; Ultra required by this suite's Carbon policy | `gemini-4-neon-high` | `gemini-4-carbon-high` | `gemini-4-neon-high` |

For straightforward implementation in `budget`, `/setup-kin-studio budget straightforward` saves `gemini-4-hydrogen-high` for Work. Review and Grade stay unchanged. All skills, including skill edits and deep questions, use these role mappings; there are no hidden vendor or skill-specific overrides.

## Persistent selection

`config.py` in this folder is the executable source of truth for mappings and validation. From the project being worked on, run it using its absolute installed path:

```sh
python3 /absolute/path/to/kin-studio/config.py show
python3 /absolute/path/to/kin-studio/config.py resolve review
```

Resolution is automatic for `kin-studio`, `delegate`, and `escalate`: project config `<git-root>/.agents/kin-studio-config.json`, then global `~/.agents/kin-studio-config.json`, then `budget` without writing a file. Outside Git, the current directory is the project root. Pass `--project-root /absolute/project` when running elsewhere. A project config replaces the entire global selection; fields are not merged. Invalid config is an error, never an excuse to silently choose another model.

`/setup-kin-studio [cheap|budget|heavy]` writes the global config by default. Add `project` for a project override. A later setup affects future launches; existing sessions retain their model. Explicit user selections are saved through setup before launching, rather than competing with disk state. The current parent model is not changed by setup.

Example saved config:

```json
{
  "version": 1,
  "mode": "budget",
  "models": {
    "work": "gemini-4-neon-medium",
    "review": "gemini-4-neon-high",
    "grade": "gemini-4-hydrogen-high"
  }
}
```

## Dispatch and escalation

Launch fresh roles through `../delegate/SKILL.md` using `agy -p "<self-contained prompt>" --model <resolved-model>`. Include the project path, selected mode, resolved roles, goal, file or diff paths, exact rubric and output location. Do not assume a conversation or model is inherited. Verify actual launch/model details from the CLI result; do not report success from a proposed command.

Before the first launch, check `agy models` and account access. This suite reserves Carbon for explicitly selected `heavy`/Ultra usage. This is a suite quota policy, not a claim that every paid Pro account lacks Carbon. If a required model cannot launch, report that role unavailable and offer an explicit mode change; do not silently replace it or bypass independent review.

When a fix loop stalls, stop editing and follow `../escalate/SKILL.md`. `config.py resolve escalate` returns `gemini-4-neon-high` in `cheap`/`budget`, or `gemini-4-carbon-high` in `heavy`. Summarize failed hypotheses and observations, run one fresh advisor or ask the user to invoke `/boost`. If the advisor cannot produce a justified new route, report blocked. Never repeat the same failed conditions indefinitely.

References: [model IDs and access](https://antigravity.google/docs/models/), [headless execution](https://antigravity.google/docs/cli/headless/).
