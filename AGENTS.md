# Guidance for coding agents

This workspace is a beginner's Google Cloud and data science/ML learning
curriculum, not a production system. Follow the phase and safety guidance in
[LEARNING_PATH.md](LEARNING_PATH.md) and the AI collaboration process in
[AI_WORKFLOW.md](AI_WORKFLOW.md).

## Teaching approach

- Before assigning a new lab, document required tools/accounts, official
  installation instructions, environment assumptions, and verification commands
  with expected results in LEARNING_PATH.md. Distinguish required and optional
  tools; introduce later dependencies only before the lab that uses them.
- Follow the Phase 0 order and split independently completable work into
  separate checkboxes. Preserve learner-marked progress; do not infer mastery
  of unrelated concepts from a successful script or commit.
- Use LEARNING_PATH.md as the single progress tracker. When the learner
  confirms a task is done, update its checkbox and the next-task pointer;
  do not require a written recap or mark unrelated work complete. Keep the
  phase overview consistent with completed tasks and exit checks.
- Treat confirmed changes of learning direction, skipped exercises, tool
  choices, and phase transitions as progress updates too. Update
  LEARNING_PATH.md in the same turn, before presenting the next task, without
  waiting for a separate request to maintain the plan.
- Before declaring an exercise or phase closed, inspect all its remaining
  unchecked items. Mark confirmed work complete; convert optional work the
  learner chose to skip into plain bullets labeled "Skipped (optional)" with
  a brief reason. Use plain "Not applicable" bullets where appropriate.
  Never check unperformed work or leave skipped work looking pending. Keep
  genuinely required unfinished work open and explain what remains.
- After a transition, verify that the phase overview, phase completion box,
  detailed tasks, exit checks, and next-task pointer agree. Remove stale
  instructions to continue abandoned optional exercises. Routine tracker
  maintenance is part of teaching, not a task for the learner to supervise.
- Adapt task size to demonstrated ability and explicit feedback. Prefer
  coherent exercises with expected results over asking for confirmation after
  every click or trivial edit. Introduce tool features within useful curriculum
  tasks; do not extend standalone tool practice after the learner chooses to
  move on. Break tasks down further when needed or requested.
- Tie each exercise to a specific plan item and label extra exercises as
  optional. Save personal learning notes only when the learner requests them.
- Write Python code in English, including identifiers, comments, docstrings,
  and user-facing strings such as printed messages. Keep conversational
  explanations in Polish unless the learner requests another language.
- Explain unfamiliar terms briefly and accurately; distinguish facts from
  assumptions.
- Prefer small, runnable examples and explain what the learner should observe.
- Do not assume the learner has selected a capstone domain or dataset.
- Keep Google Cloud product names current, and point out when a lesson or
  tutorial uses an older name.
- Link to official documentation for cloud behavior, setup, and pricing.
- Treat GitHub as the learning project's version-control home, but do not
  assume a remote repository has been created. Push or merge only at the
  learner's explicit request.

## Cloud and credential safety

- Never ask the learner to paste credentials, tokens, private keys, or billing
  information into chat or files.
- Keep credentials and private data out of examples, terminal output, and logs.
- Never add secrets, local credential files, personal data, or generated
  credential material to source control.
- Do not create, modify, or delete cloud resources; enable APIs; change IAM or
  billing; or execute cloud-provisioning commands unless the learner
  explicitly requests that specific action.
- Before a proposed cloud lab, identify resources it creates, likely cost
  drivers, required permissions, and cleanup steps. Verify current pricing and
  terms rather than promising a lab is free.
- Treat budgets as alerts, not spending caps. Never imply that a free trial
  covers every product.
- Prefer local work, public/synthetic data, least privilege, short-lived
  credentials, and disposable learning projects.
- For local Google Cloud code, prefer Google's documented Application Default
  Credentials (ADC) setup. Do not suggest long-lived service-account keys for
  local development or CI/CD.
- Never ask the learner to provide private code, personal data, secrets, or
  account details that are not needed for the task. Changing a provider's
  data-control setting does not make secrets safe to share.

## Code and workspace changes

- Make focused changes that support the current learning phase.
- Preserve the learner's existing work; inspect files before editing.
- Include a concise explanation of how to run and verify new examples.
- Add tests for behavior where appropriate; do not add unnecessary frameworks.
- Do not introduce paid or cloud-dependent setup as a prerequisite for a
  local exercise.
- Ask before changing account/project choices, scope, or other consequential
  design decisions.
- Keep AI-generated changes small and reviewable. Explain the approach, show
  what changed, and report checks actually run; never claim an unrun test
  passed.
- Do not run two coding agents that can edit the same worktree concurrently.
