# kin-studio (Google Antigravity `agy` Edition)

[![Giấy phép MIT](https://img.shields.io/badge/License-MIT-4f46e5?style=flat-square)](https://github.com/kienit2407/kin-studio/blob/main/LICENSE)

Hướng dẫn sử dụng chi tiết (Tiếng Việt): [INSTRUCTIONS.md](./INSTRUCTIONS.md)

A general-purpose Agent Skills suite for Google Antigravity and Gemini 4 Hydrogen, Neon and Carbon. It keeps **38 skills** and three playbooks: feature, refactoring and multi-phase plan.

## Workflow

**plan → build → prove → review → merge**

- **Plan:** trace the problem, define acceptance checks and use Antigravity's native `/plan` for substantial changes.
- **Build:** implement bounded changes on the Work model; use `/swarm` or Orchestrator for independent modules when useful.
- **Prove:** run relevant checks against the real artifact. Use `/browser` for web UI interactions and state transitions.
- **Review:** start an independent `agy -p` session on the Review model; grade test evidence on the Grade model.
- **Merge:** apply current-head verification gates when a merge is authorized. Local-only requests end with a reviewable diff and verification report.

Trivial low-risk 1–2 file edits use direct `git diff` verification. Substantial changes keep independent review and grading. A stalled fix loop stops for one fresh advisor or the user's `/boost`; it does not accumulate speculative patches.

## Install

Requires Node.js/npm for `npx`, Python 3.10+ for the config/helper scripts, and an authenticated Antigravity CLI (`agy`) for headless work. Verify models available to your account with `agy models`.

Global install from your published copy (replace both placeholders):

```sh
npx skills@latest add <your-github-username>/<repo-name> -a antigravity -g
```

Install all skills together when you want every sibling link available:

```sh
npx skills@latest add <your-github-username>/<repo-name> -a antigravity -g --skill '*' --yes
```

Until you publish a copy, install from this local checkout:

```sh
npx skills@latest add /absolute/path/to/kin-studio -a antigravity -g --skill '*' --yes
```

`core.txt` lists the 17 core workflow skills. Keep referenced sibling skills together when selecting a subset. This README does not point installation at a fork that has not been created.

| Scope | Location / purpose |
|---|---|
| Global shared collection | `~/.agents/skills/` — reusable workflow and engineering skills |
| Project | `<project>/.agents/skills/` — project-specific UI, design and stack skills |
| Version-specific compatibility | `~/.gemini/antigravity/skills/` — used by some installations/tooling; verify discovery |

Do not install the same skill in Global and Project paths, or copy it into multiple discovery directories. Let `npx skills` create the agent links and inspect its reported destinations. Antigravity versions differ: the [current App/CLI skill documentation](https://antigravity.google/docs/skills/) lists `~/.gemini/config/skills/` as the native global discovery location. If manual installation is needed, use one shared collection with a link into the discovery location for your installed version, and verify that the skill is listed once. The suite's config file under `~/.agents/` is independent of where the loader discovers skill files.

Start a new Antigravity session after installation and run `/setup-kin-studio budget`. Update published installations with `npx skills@latest update`.

## Gemini 4 budget modes

| Mode | Work | Review | Grade |
|---|---|---|---|
| `cheap` — small edits | `gemini-4-hydrogen-medium` | `gemini-4-neon-high` | `gemini-4-hydrogen-high` |
| `budget` — default, everyday Pro/Ultra work | `gemini-4-neon-medium` | `gemini-4-neon-high` | `gemini-4-hydrogen-high` |
| `heavy` — complex work, Ultra policy | `gemini-4-neon-high` | `gemini-4-carbon-high` | `gemini-4-neon-high` |

For straightforward budget implementation, Work can be `gemini-4-hydrogen-high`. Thinking levels are part of each slug. This suite reserves Carbon for `heavy`/Ultra as a quota policy; account availability can change and paid Pro accounts may also expose Carbon. See [Antigravity model documentation](https://antigravity.google/docs/models/) and check your account before launching. Tier labels express intended usage, not measured quota guarantees.

```text
/setup-kin-studio cheap
/setup-kin-studio budget
/setup-kin-studio budget straightforward
/setup-kin-studio heavy
/setup-kin-studio budget project
```

Setup persists the mode and resolved role models to `~/.agents/kin-studio-config.json`, or `<git-root>/.agents/kin-studio-config.json` with `project`. Project config overrides the complete global selection; without either, `budget` is used without writing a file. Invalid config fails visibly. Future launches use the saved mapping automatically; running sessions and the current parent model are unchanged.

Find `kin-studio/config.py` in the installed skill collection. From the project being worked on:

```sh
python3 /absolute/path/to/kin-studio/config.py show
python3 /absolute/path/to/kin-studio/config.py resolve review
```

The executable mapping, precedence and schema live in `kin-studio/config.py`; [models.md](kin-studio/models.md) explains them. [delegate](delegate/SKILL.md) defines fresh-context dispatch, and [escalate](escalate/SKILL.md) defines stalled-loop recovery. Review prompts carry the requirements, target files or diff, exact rubric and protected state. See [headless CLI documentation](https://antigravity.google/docs/cli/headless/).

## Check a local change

Runtime helpers use the Python standard library. Repository structure checks additionally need PyYAML:

```sh
python3 -m pip install -r scripts/requirements-check.txt
bash scripts/check.sh
python3 -B -m unittest discover -s scripts/tests -v
npx skills@latest add . -a antigravity --list
```

These commands check structure, links, naming, config persistence/precedence and helper behavior; `--list` discovers skills without installing them. They do not prove a live model launch or account access. Verify those in an authenticated `agy` environment before claiming an end-to-end pass.

## Credits

Forked and adapted from [ducquocai/quoc-studio](https://github.com/ducquocai/quoc-studio). Original copyright and MIT license are preserved in [LICENSE](LICENSE).

Upstream's third-party sources include [pstack](https://github.com/backnotprop/pstack) by Lauren Tan, [mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock, [pi-autoresearch](https://github.com/davebcn87/pi-autoresearch) by Tobi Lutke and David Cortés (inspired by [karpathy/autoresearch](https://github.com/karpathy/autoresearch)), and [show-me](https://github.com/humanlayer/skills) by Dex Horthy. Research-specific skills have been removed from this edition; historical notices remain preserved. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for attribution scope and license copies.
