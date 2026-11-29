# Google Cloud for Data Science and ML

This workspace is a guided, hands-on learning path for someone starting from
zero with Google Cloud. It is designed to be used with Visual Studio Code and
GitHub, with AI assistance from the first local exercise. It builds
understanding gradually: account and project setup, cloud foundations, data
work, machine learning, deployment, and operations.

**There is no capstone project choice yet.** The early stages use small,
disposable exercises and public or synthetic data. We will choose a larger
project only after exploring the platform and identifying what you enjoy.

## Start here

Track completed tasks and your next step in the
[learning plan progress overview](LEARNING_PATH.md#progress-overview).
Change `- [ ]` to `- [x]` in the plan, or simply say the task is done in chat.
No written recap is required.

1. Read the [starting requirements](LEARNING_PATH.md#starting-requirements--before-the-first-exercise)
   and install the required tools, then [prepare your local Python environment](LEARNING_PATH.md#local-python-setup).
   Follow the [Phase 0 order](LEARNING_PATH.md#phase-0-order).
2. Try the [first local exercise](LEARNING_PATH.md#first-local-exercise).
   Predict the count for four sample measurements, then run
   `uv run latency.py` to check it. This runs entirely on your computer.
3. Continue with the rest of Phase 0 in the [learning path](LEARNING_PATH.md).
   Use its exit check to decide when you are ready for the first cloud phase.
4. Use the [AI workflow](AI_WORKFLOW.md) when asking for help or reviewing a
   change. Edit the shared assistant rules in [AGENTS.md](AGENTS.md).

## How we will work

- Learn one concept, do a small lab, then explain the trade-offs in your own
  words.
- Use Copilot and Codex as tutors and coding assistants from the start, but
  review, run, and understand every change before keeping it.
- Use Git and GitHub to make changes reviewable and recoverable; keep secrets
  and private data out of prompts and commits.
- Keep code, notes, and infrastructure definitions in this workspace; never
  put credentials or private data in Git.
- Treat cloud usage as potentially billable. Review current product pricing
  and trial terms before creating resources.
- Ask before enabling paid services, changing billing, creating cloud
  resources, or deleting resources.
- Keep the learning project separate from production workloads.

Cloud product names, free-tier rules, and documentation change. Check the
official links and current pricing when you reach each cloud lab.
