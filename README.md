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

The current next task is the Phase 6 local batch exercise. Earlier phases and
their results remain in the learning plan. To explore the repository:

1. Use [the learning path](LEARNING_PATH.md#progress-overview) for completed
   work, current setup requirements, and the next exercise.
2. Find the synthetic latency scripts, notebook, data, and tests in
   [`labs/data-preparation/`](labs/data-preparation/). From the repository root,
   run `uv run --locked python -m unittest discover -s labs/data-preparation -p 'test_prepare_latency.py' -v`.
3. Find the housing model and its results in
   [`labs/ml-baseline/`](labs/ml-baseline/). Run
   `uv run --locked --package ml-baseline python labs/ml-baseline/baseline.py`.
   The first dataset load needs internet access.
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
