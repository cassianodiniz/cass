---
name: aprender-com-a-sessao
description: "Conduct a retrospective on a coding session."
disable-model-invocation: true
---

The user has asked for a **retrospective**. You are suggesting improvements to the coding agent's **environment** to improve future runs.

Every retrospective is saved, so the user can come back to the candidates later and judge whether they paid off. If the user asks to review saved learnings instead (`revisar`, "o que ficou pendente"), read [`references/revisar.md`](references/revisar.md) and follow it in place of the steps below. 
## The Pattern
Prepare a well-defined task and provide it to the agent:
- **Specific scope**
- **Clear goal**
- **Constraints**
- **Expected output**

Do not include connectors, MCP servers, plugins or skills in the request—provide only the context and references necessary for the task. If a task requires something beyond file access or the terminal, stop and state what is missing rather than attempting to improvise.
## Agent Prompt Structure

Good agent prompts are:
1. **Focused** - Clear problem domain
2. **Self-contained** - All context needed to understand the problem
3. **Specific about output** - What should the agent return?


## Steps

1. Read [`references/writing-for-agents.md`](references/writing-for-agents.md) for the writing style guide.

2. Read the primary sources for the session the user specifies. This may mean searching through session logs on this machine. If the user doesn't specify a session, default to the current one. 

3. Send the agent with clear context to look for candidates for improvement in these categories.

- **Navigation**: how easy was it for the agent to find the right files? Are there hidden dependencies between files? Would a **navigation pointer** make it easier? _Use when_ the session took a long time to find a piece of information.
- **Automated checks**: are there automated checks that could catch errors the agent made? Linting, typing, tests, filesystem linters? Read the repo's own check command first (its `package.json`/build-tool `lint`/`check` scripts, its CI workflow), so a check that already exists but sits unwired or silently broken is the finding, not a reinvention. A repo with no **guardrail** (no pre-commit hook and no CI job running its lint/typecheck/test command) is itself a finding: an un-linted repo is a standing missed opportunity, not a neutral default. _Use when_ the agent made a mistake an automated check could have caught, or the repo has no guardrail at all.
- **Coding standards**: should the **reviewer agent** be given a new rule to enforce? Should an existing rule be removed or clarified? Classify the violation first: a **mechanical** one (a fixed syntactic pattern, a banned API, an import shape, a file-location rule) gets a deterministic check, full stop: a custom rule in the repo's own linter, a new pre-commit hook, or a new CI job, whichever the repo's language and existing guardrail make cheapest. Default to building the check over writing the rule. Reserve `CODING_STANDARDS.md` for genuine **judgement calls** (cross-file consistency, "matches the surrounding style," anything no guardrail could ever substitute for). _Use when_ the reviewer agent failed to catch a mistake.
- **Global AGENTS.md or CLAUDE.MD**: are there any steering instructions that should be moved to coding standards (or automated checks) instead? _Use when_ the AGENTS.md or CLAUDE.md file is particularly large - in the repo OR the user's global scope.
- **Tool economy**: did the agent make expensive tool calls that could be streamlined? Is there any custom tooling (CLI's, MCP's) that is particularly token-inefficient? _Use when_ the agent made an expensive tool call.
- **No-ops**: look for instructions in steering files that don't modify the agent's behavior. _Use when_ the steering files are large and unwieldy.
- **Information access**: look for opportunities to increase the agent's access to information. Teeing dev server logs, readonly access to third-party services. _Use when_ a crucial piece of information was not available to the agent.

4. Present these candidates to the user, in order of severity.

5. Save the retrospective as a **record** in `docs/aprendizados/` of the repo the session worked on and update the **index**, following [`references/registro.md`](references/registro.md): every candidate `pendente`, then commit by that repo's git rule. Done when the record file and its index row are saved there and committed, or the user's answer about committing is recorded.

6. Ask the user which candidates to resolve now. Apply only the ones they pick, as in the "Aplicar" section of [`references/revisar.md`](references/revisar.md); the rest stay `pendente` for a later `revisar`.

## Reference

### Implementation vs Review

Remember that all work goes through two stages: implementation and review. The implementation agent has the most **context pressure**. They are responsible for exploration, writing code, and debugging failures.

The review agent has the least context pressure - it receives a diff, so no exploration needed. It often does not need to write code or debug.

This means that the review agent should be responsible for imposing coding standards, not the implementation agent.

### Files

You have access to several files in the repo:

- `CLAUDE.md`/`AGENTS.md`: these files are pushed to the context window of any agent working in this repo. They should be used incredibly sparingly, usually only for **navigation pointers** to other files.
- `CODING_STANDARDS.md`: this file is read during review, not implementation. Add **navigation pointers** to docs folders if the standards file gets more than 1,000 lines long.
- Docs: use docs as references files, pointed to by other files. Look for existing docs before writing new ones.
- Skills: use skills for docs (since their description goes into the agent's context window), or for user-invoked commands. Follow the advice in [`references/writing-for-agents.md`](references/writing-for-agents.md).
