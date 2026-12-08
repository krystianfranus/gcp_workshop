# Using AI to build software: a practical workflow

This guide is for learning with GitHub Copilot Free and Codex through a
ChatGPT Plus subscription in Visual Studio Code. Plan features, usage limits,
availability, and data controls can change; check the linked official pages
before relying on a specific capability.

## The recommendation for this workspace

Keep the setup you already have:

- **Visual Studio Code** remains the editor and the place where you inspect
  files, diffs, tests, and terminal output.
- **Git and GitHub** provide version history, remote source hosting, issues,
  pull requests, and automated checks. GitHub should not be your only backup
  for important work.
- **Copilot Free** is useful for inline suggestions and quick questions, with
  limited features/usage and automatic model selection according to the
  current plan page.
- **Codex with ChatGPT Plus** can work through the official VS Code extension
  or, later, its CLI. Codex usage limits vary by plan; Codex Cloud access is
  subject to current plan eligibility, rollout, and settings.

This is a good beginner setup, not an outdated one. You do not need to switch
to a new "AI-first" editor or buy another subscription to learn cloud,
software engineering, or ML. The important modern practice is not using the
largest number of agents: it is keeping tasks scoped, changes reviewable,
checks repeatable, and a human accountable for the result.

Use Copilot and Codex as complementary tools, not as two autonomous developers
working on the same files at the same time:

- Ask **Copilot** for small, contextual help while you work: explain a symbol,
  suggest a test case, or complete a small piece of code.
- Ask **Codex** for a bounded task across a few files, a test-backed change,
  or a second opinion on a diff. The Codex extension can work in VS Code; its
  CLI is an optional later tool.
- You define the desired behavior, choose whether to apply changes, inspect
  the result, run checks, and decide what to commit or merge.

## Language convention

Use English for Python code in files and chat examples, including identifiers,
comments, docstrings, and user-facing strings such as printed messages. Explain
the exercises and changes to the learner in Polish unless requested otherwise.
Keep this convention in assistant-generated code as well as learner exercises.

## Trying Agent in Phase 0

In Copilot Chat, use **Ask** for a hint while solving the first local
exercise. When you can predict the output, try **Agent** for one edit.
For example, ask it to “Change only the comparison in `labs/data-preparation/latency.py` so that
a response of exactly 100 ms counts as slow.” Inspect the changed line and run
the script yourself. The count should rise from 2 to 3.
[VS Code guide to agent modes](https://code.visualstudio.com/learn/foundations/introduction-to-agent-first-development)

The separate **Agents** window helps you track several sessions or projects.
For Phase 0, one conversation beside your code is enough.
[VS Code Agents window](https://code.visualstudio.com/docs/agents/run/agents-window)

## Where to edit assistant instructions

Keep shared teaching, cloud, and Git rules in the root [AGENTS.md](AGENTS.md).
Codex and Copilot Chat in VS Code both support it. Copilot Chat on GitHub.com
uses the repository-wide [Copilot instructions](.github/copilot-instructions.md),
which direct it to read the shared file. Edit `AGENTS.md` when a rule changes.
[Codex instruction discovery](https://developers.openai.com/codex/guides/agents-md/) · [Copilot support by environment](https://docs.github.com/en/copilot/reference/custom-instructions-support)

## The repeatable AI-assisted loop

Use this loop from the very first local exercise:

1. **Understand the task.** Write down the goal, constraints, and what a
   correct result would look like. For a learning exercise, include what you
   want to understand, not just what code you want generated.
2. **Ask for an explanation or plan first.** Have the assistant state its
   assumptions, files it expects to change, and how the result should be
   verified. Correct misunderstandings before implementation.
3. **Make a Git checkpoint.** Check `git status`, then commit or create a
   branch before a risky or multi-file change. Never rely on an agent's memory
   as your undo mechanism.
4. **Give one bounded implementation task.** State allowed files, explicit
   exclusions, behavior, and relevant commands. Ask the agent not to change
   unrelated code or run cloud operations.
5. **Inspect the diff yourself.** Read every changed file and look for
   unnecessary dependencies, broad permissions, hard-coded assumptions,
   missing error handling, unsafe data handling, and accidental generated
   files.
6. **Verify independently.** Run the relevant tests, formatter, linter, or
   local example yourself. Inspect outputs and edge cases. A test written by
   the same agent is useful, but is not independent proof that the behavior is
   correct.
7. **Ask for a review, not an automatic approval.** A second assistant can
   look for missed cases, but you must verify each finding against the code
   and requirements.
8. **Commit a coherent change.** Use a clear commit message. Push and open a
   GitHub pull request when that is part of the exercise; review the final
   diff before merging.
9. **Mark progress.** Use the checkboxes in [LEARNING_PATH.md](LEARNING_PATH.md).
   A simple confirmation that the task is done is enough; the assistant updates
   the relevant checkbox and next task. Personal notes and written recaps are
   optional and saved only when requested. Explicit lab deliverables still apply.

For a tiny autocomplete, a full plan/review cycle is unnecessary. The same
principle still applies: read the suggestion and run the code.

## A prompt template

Adapt this instead of sending a vague "build the whole project" request:

```text
Goal:
[One observable outcome.]

Learning goal:
[What I want to understand while doing this.]

Context:
[Relevant files, current behavior, and constraints.]

Acceptance criteria:
- [Observable requirement.]
- [Test or command that should verify it.]

Scope:
- You may edit: [specific files or directory].
- Do not edit: [explicit exclusions].
- Do not install dependencies, access the network, or create/change/delete
  cloud resources unless I explicitly ask.

Before editing, summarize your understanding and proposed steps. After
editing, explain the diff and report exactly which checks you ran and their
results. Do not claim a check passed if it was not run.
```

In early lessons, ask the assistant to teach and demonstrate, not just produce
an answer. For example:

> Explain what this Python function does in beginner-friendly language. Give
> me a small example and one edge case to think about. Do not change files.

## Good uses and risky uses

**Good uses**

- Explain an unfamiliar error message or a small piece of code.
- Brainstorm test cases before implementation.
- Generate a first draft of a small function, test, README section, or query.
- Compare two approaches and ask for their trade-offs.
- Review a focused diff for likely bugs, security problems, or missing tests.
- Help turn a cloud architecture idea into questions about cost, identity,
  regions, reliability, and cleanup.

**Do not**

- Paste credentials, API keys, service-account keys, recovery codes, billing
  details, customer data, or sensitive work code into prompts.
- Treat generated commands as safe to run. Read commands that install,
  delete, publish, provision, change permissions, or incur cost before
  execution.
- Accept generated IAM roles, Terraform plans, SQL queries, dependencies, or
  security settings without understanding their effect.
- Let an agent silently broaden the task, rewrite unrelated files, commit,
  push, merge, or modify cloud resources.
- Assume a plausible explanation, cited link, package name, API, or test
  result is real. Verify facts against the code, output, or official
  documentation.
- Use AI output as evidence that an ML model is fair, accurate, safe, or
  suitable for a real decision.

For cloud work, give the assistant no authority to provision by default.
Before any cloud command or design is used, inspect its target project,
identity, permissions, likely cost, and cleanup procedure. Google Cloud
budgets are alerts, not hard spending limits.

## Privacy and account settings

AI product settings and plan terms are specific to the provider, account, and
feature. Review them yourself; do not paste confidential material just
because a setting is changed.

- OpenAI's current guidance says personal Free, Plus, and Pro users can
  control whether new conversations and Codex tasks are used to improve
  models. The account setting is under **Settings > Data controls > Improve
  the model for everyone**. Check the current policy and decide whether to
  turn it off. The policy also says that submitting thumbs-up/down feedback
  may allow the associated conversation to be used to improve models, even
  after opting out. This is not a substitute for keeping secrets and private
  data out of prompts.
- Check GitHub Copilot's current plan, privacy, and responsible-use
  documentation for the exact features and controls available to your
  account.
- Keep the learning repository private while it contains personal notes or
  unfinished work. Public repositories are visible to everyone; public data
  should still contain no credentials.
- Never place secrets in repository instructions such as `AGENTS.md` or
  `.github/copilot-instructions.md`. Those files are context for tools, not a
  secret store.

## GitHub habits to learn early

- Use a private repository initially if you are learning with personal notes.
- Make small commits with clear messages. Check `git diff` before staging and
  `git status` before committing.
- Use a short-lived branch for a change; open a pull request so the diff and
  rationale are reviewed before merging.
- Add automated checks gradually: begin with a local test command, then run
  the same checks in GitHub Actions.
- Add credentials only through a suitable secret/identity mechanism when
  genuinely required. Prefer workload identity federation for CI to
  long-lived cloud keys.
- Enable available GitHub repository protections and secret-scanning features
  when appropriate. Availability may differ between public and private
  repositories and can change over time.

## Official references

- [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans)
- [Responsible use of Copilot inline suggestions](https://docs.github.com/en/copilot/responsible-use/inline-suggestions)
- [GitHub repository best practices](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)
- [Codex IDE extension](https://developers.openai.com/codex/ide/)
- [Using Codex with a ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
- [OpenAI data controls and model improvement](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance)
