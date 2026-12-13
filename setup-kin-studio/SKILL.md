---
name: setup-kin-studio
description: Save kin-studio's Gemini 4 budget mode and role models for future Antigravity sessions, globally or for one project.
---

# Set up kin-studio

Usage: `/setup-kin-studio [cheap|budget|heavy] [project] [straightforward]`.

1. Read `../kin-studio/models.md`. With no mode, use `budget`; do not ask routine setup questions. Reject unsupported arguments without writing config. `straightforward` is valid only with `budget`. `heavy` reserves Carbon for Google AI Ultra under this suite's policy; explain this when selected. Do not claim account access has been verified unless `agy models` and a launch confirm it.
2. Locate `../kin-studio/config.py` relative to this installed skill and resolve its absolute path. Run from the target project, or pass `--project-root /absolute/project` explicitly. Write the global config by default:

   ```sh
   python3 /absolute/path/to/kin-studio/config.py set budget
   ```

   Substitute the requested mode. For `project`, add `--scope project` to save `<git-root>/.agents/kin-studio-config.json`. For `straightforward`, add `--straightforward`. Global selection is stored in `~/.agents/kin-studio-config.json`. The file contains the mode and resolved Work, Review and Grade IDs, and is replaced atomically. Invalid existing files and symlinks are refused; report the error and preserve them.
3. Run `config.py show` with the same project root. Report `saved_to`, effective `source`, selected mode and all three roles. If a project override shadows a global write, show both facts; never claim the global write changed that project's active mode. To use global settings again, remove only the project override when requested.
4. `kin-studio`, `delegate` and `escalate` resolve this file automatically before dispatch. New sessions retain the saved selection. Running agents and the active parent model are unchanged; recommend the Work model and let the user switch the parent with Antigravity's `/model` control if desired.

Install shared workflow and engineering skills once in `~/.agents/skills/`. Keep project-specific UI, design and stack skills in `.agents/skills/`. Some installations use `~/.gemini/antigravity/skills/`; verify discovery in that installation instead of copying duplicate skills into both paths. Current App/CLI discovery details are linked from the repository README.

Done when the saved file is read back and the effective mode and role mapping are reported. No prompt hook or plugin installation is needed.
