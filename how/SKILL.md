---
name: how
description: Use for "how does X work", code walkthroughs before changing something, and placement or ownership questions such as "where should this live" or "which package owns this". Use why for motivation.
---

# How

Explain how an area of the codebase works. Output: an architectural explanation a senior engineer new to the area can use to start working in it. Done when the reader can name the parts, the runtime flow between them, and where a change belongs.

If the scope or a term in the question has two readings, name the reading you chose and explore. The user can redirect.

1. **Explain.** Start one read-only subagent that explores and explains in one pass, following `../delegate/SKILL.md`. Use a fresh `agy -p` session when no built-in subagent tool is available. If no dispatch method can run, explore directly and report the missing independent pass. Give it the user's question and this brief:

   > You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase. Cite `file:line` for every claim.

   Done when the subagent returned its explanation with `file:line` citations.
2. **Present.** Show the subagent's output. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it. Done when the user has the explanation.

When the question is about a library or method other projects solve too, inspect official documentation and maintained reference implementations, citing what supports the explanation. For motivation and history, use `why`. For something broken or slow, use `../diagnosing-bugs/SKILL.md`.
