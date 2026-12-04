# Google Cloud for Data Science and Machine Learning

## Progress overview

**Current phase:** Phase 1 — Console review complete; budget savings-filter
verification and CLI setup remain.
The learner reports basic Google Cloud knowledge and confirmed successful
Free Trial registration and verification (2026-12-04). At the learner's
request, the assistant reviewed and summarized the terms. The learner accepted
Free Trial with a later upgrade only if needed; the existing learning project
is linked to the trial; the monthly alerts-only budget was created on
2026-12-04. Its Savings filters need verification because the setup guidance
mistakenly treated "Savings programmes" as promotional credits. Phase 0
requirements, exit checks, and local review are complete;
the optional marimo introduction is closed at the learner's request.
**Next learning task:** Reopen `learning-monthly-alerts` and verify its Savings
filters. Then install the Google Cloud CLI (`gcloud`); decide whether the Cloud
Code extension is useful. Before using the CLI, verify its selected account and
project. No workloads or other cloud resources need to be created.
The learner confirmed `My First Project` is linked to the trial.
The learner corrected the earlier report: signup did create `My First Project`.
Do not create a duplicate project. The learner describes the environment as
personal and recognizes the organization that supplies inherited IAM roles;
the origin of its organization-level setup remains unverified. The English
interface works. Use English Console labels in future instructions, with
explanations in Polish. Defer paid upgrade until needed.
**Session handoff (2026-12-04):** Read `AGENTS.md`, `AI_WORKFLOW.md`, and this
progress overview before resuming. The budget `learning-monthly-alerts` was
created with actual-spend thresholds 50/90/100% and billing-role email alerts.
Before relying on its cost thresholds, verify that Promotions are excluded
from the Savings filters (see the correction below).
The read-only Console review of the project, APIs, inherited IAM roles, quotas,
and billing report is complete. After the budget check, continue with CLI
installation; do not create workloads. Inspect existing uncommitted changes
before editing; no commit, push, or merge requested.
**Notebook choice:** Use marimo in VS Code for future local notebooks; retain
Jupyter basics for `.ipynb` environments. Learn further marimo features within
data analysis and ML labs rather than through a separate beginner mini-notebook.

Completed: local Python and CSV analysis, Git/GitHub and the first merged pull
request, AI review, uv dependency management, a local notebook with Restart and
Run All, and introductory cloud concepts. The marimo introduction covered cells,
Markdown, reactive dependencies, duplicate-definition and runtime-error recovery,
a working threshold slider, and script execution. Detailed evidence is in Phase 0.
Continue in Polish with English terminology alongside new concepts. Give coherent
tasks with expected results rather than asking for confirmation after each click.
Break work into smaller steps when a new concept or difficulty warrants it.

The learner chose a public GitHub repository and SSH remote
`git@github.com:krystianfranus/gcp_workshop.git`; 2FA and SSH authentication
were confirmed. The Phase 0 completion changes include the reviewed plan,
the notebook without saved outputs, `pyproject.toml`, and `uv.lock`.
The learner authorized publishing these changes through a PR into `main`.
Check current Git status before later work; future publication requires its
own explicit request.

Use this file as the single progress tracker. Change `- [ ]` to `- [x]` when
an item is complete. A simple “done” in chat is enough for the assistant to
update the relevant item; no written results or recap are required.

The phase boxes below summarize completion. Check a phase after its applicable
tasks and exit checks are complete. Optional or conditional tasks remain
optional: replace the checkbox with a plain bullet labeled `Skipped (optional)`
or `Not applicable` when appropriate, rather than checking an unperformed task
or leaving it looking pending. Learning topics and reference links
are a syllabus, not a separate checklist.

- [x] [Phase 0 — Orientation and local foundations](#phase-0)
- [ ] [Phase 1 — Account, billing awareness, and the resource model](#phase-1)
- [ ] [Phase 2 — Identity, authentication, and secure local development](#phase-2)
- [ ] [Phase 3 — Cloud Storage and BigQuery foundations](#phase-3)
- [ ] [Phase 4 — Data preparation and repeatable analysis](#phase-4)
- [ ] [Phase 5 — Machine learning fundamentals and a local baseline](#phase-5)
- [ ] [Phase 6 — Containers and a first deployment](#phase-6)
- [ ] [Phase 7 — Managed ML and MLOps concepts](#phase-7)
- [ ] [Phase 8 — Infrastructure as code and repeatable environments](#phase-8)
- [ ] [Phase 9 — CI/CD, observability, and operating safely](#phase-9)
- [ ] [Phase 10 — Choose a capstone and complete the lifecycle](#phase-10)

## Purpose and approach

This is a long-term, practical curriculum for a complete beginner to Google
Cloud. It takes you from local development in Visual Studio Code, GitHub, and
AI-assisted coding through cloud setup, data engineering, machine learning,
deployment, and responsible operation.

We will **not choose a final project yet**. For the first part of the course,
we will use small exercises, synthetic data, and carefully selected public
datasets. After you have tried data analysis, a cloud data workflow, and a
basic model, we will choose a capstone together based on your interests,
available time, and acceptable cost.

### Language convention

Write all Python examples and exercises in English: identifiers, comments,
docstrings, and user-facing strings (including printed messages). This applies
to both code in files and snippets shared in chat. Conversational explanations
remain in Polish unless the learner requests another language.

### Suggested pace

- Plan on roughly **4–6 hours per week**. A phase can take longer; there is no
  deadline.
- Expect approximately **6–9 months** for the full path, depending on how much
  optional material you pursue.
- Each week: learn a concept, do a lab, check the result, and mark progress
  before moving on. Personal notes are optional.
- Use AI assistance from the first local exercise, while keeping yourself
  responsible for understanding, testing, and accepting each change.
- Prefer small, repeatable experiments over leaving cloud services running.

### What you should be able to do by the end

You should be able to explain and demonstrate how to:

1. Organize a Google Cloud environment using projects, APIs, IAM, and billing
   controls.
2. Develop locally in VS Code and authenticate safely without putting keys in
   source code.
3. Store, query, validate, and transform data using Cloud Storage and BigQuery.
4. Build a reproducible ML workflow, establish a baseline, evaluate it, and
   track its inputs and outputs.
5. Package and deploy a small service or batch workload, then inspect logs,
   health, and costs.
6. Describe how CI/CD, infrastructure as code, monitoring, security, and
   governance fit into a real project.
7. Make informed choices about when a managed ML platform is useful and when
   simpler tools are enough.
8. Use Git and GitHub branches, commits, pull requests, and automated checks
   to make your work traceable and reviewable.
9. Work effectively with AI coding assistants: give bounded tasks, protect
    sensitive information, verify generated work, and retain engineering
    judgment.

## Important safety and cost notes

Cloud services can create charges. A free trial, free tier, quota, budget, or
alert is **not** a universal spending cap. In particular:

- Before using trial credit, check which products it covers for your signup
  or upgrade date. Read the exclusions for managed ML in particular.
  [Free Trial terms and restrictions](https://docs.cloud.google.com/free/docs/free-cloud-features#during-the-free-trial)
- An alerts-only billing budget sends alerts; it does not automatically stop
  usage. Any separate spend-control feature must be evaluated for its actual
  coverage and limitations before relying on it.
- A product's free-tier allowance can vary by location, usage, and account
  status. Read the current pricing/free-tier page before each lab.
- Use a dedicated learning project, and avoid storing sensitive or personal
  data in exercises.
- When a cloud lab ends, check for and remove resources that can continue to
  incur charges. Follow the product's cleanup instructions and confirm the
  resource is gone in the Console.
- Do not create a service account key for local development. Prefer the
  documented local Application Default Credentials flow. Never paste secrets,
  tokens, private keys, or billing details into chat, notebooks, Git, or logs.
- AI plans and privacy controls vary. Review current settings for the specific
  account and service you use. Never use an AI assistant as a secure place to
  store credentials or private datasets.

If anything in the signup or billing screens is unclear, stop before
confirming and review the current official terms. We can do the initial
programming and SQL work locally before creating a cloud account.

## The learning path

Each phase has a goal, hands-on work, and an exit check. Do not skip the exit
checks; they are there to make sure the skills build on one another.

<a id="phase-0"></a>

### Phase 0 — Orientation and local foundations

**Typical duration:** 1–2 weeks  
**Cloud account required:** No

#### Scope and completion

Phase 0 establishes enough local tooling, review habits, and vocabulary to
learn cloud services safely. Its required exercises and exit checks are complete.
It does not certify independent Python proficiency or cloud administration.
Short answers confirm the specific concept asked about, not mastery of an
entire subject. Revisit concepts in later practical work instead of repeating
completed setup exercises.

| Phase 0 foundation | Where it develops next |
| --- | --- |
| CSV, lists, conditions, loops, basic validation | Phase 4: functions, modules, schema handling, and meaningful automated tests. |
| Notebook cells, kernel, Restart and Run All | Phase 4: tables, plots, and reusable code; Phase 7: cloud notebook environments. |
| `.venv`, declared dependencies, lockfile | All later Python labs; Phase 5 applies the same habits to ML dependencies. |
| Local Git, a reviewed PR, and critical use of AI | Phase 4: automated checks; Phase 9: CI/CD and operating practices. |
| Projects, identities, regions, quotas, and billing vocabulary | Phases 1–2: account/resource inspection and authentication; Phase 3: data services. |

The current examples deliberately use a small synthetic integer-valued CSV.
They reject invalid input but do not yet provide a general CSV import interface,
custom error messages for every malformed file, or shared functions between the
script and notebook. Those are natural Phase 4 improvements, not missing Phase 0
requirements. No additional framework, cloud service, or paid tool is needed
to close this phase.

Phase 0 review (2026-12-02): both scripts produced the expected results;
temporary CSV fixtures confirmed rejection of empty data, negative durations,
non-numeric values, and a missing column. Notebook code cells executed in order
in a fresh Python namespace; this review did not start a Jupyter kernel.
The learner separately confirmed Restart and Run All. The offline uv lockfile
consistency check passed. A clean-machine installation has not been tested.

Before a later commit, clear saved notebook outputs and execution counts,
review the diff (including untracked files), and include project metadata and
the lockfile while keeping `.venv` excluded. This is repository housekeeping,
not an unfinished learning assessment. No commit or push is implied.

#### Starting requirements — before the first exercise

This plan includes progress for the current learner. For a new learner, reset
all `[x]` boxes to `[ ]` and start here; existing checkmarks are not prerequisites
that a fresh machine can assume are already satisfied.

Use Windows, macOS, or Linux with permission to install local tools and an
internet connection for downloads. Use one environment consistently: if using
WSL, open the project in VS Code's WSL environment and install/run the tools
there. Do not mix Windows and Linux virtual environments.

| Tool | Purpose and installation | How to verify |
| --- | --- | --- |
| Visual Studio Code (VS Code) | Editor and integrated terminal. Follow the [OS-specific setup guide](https://code.visualstudio.com/docs/setup/setup-overview). | Open the project folder and Terminal → New Terminal. Find the version under Help → About (Code → About on macOS). |
| Microsoft Python extension | Python editing and interpreter selection. Install **Python**, publisher **Microsoft**, from Extensions; see the [Python guide](https://code.visualstudio.com/docs/languages/python). It does not install the Python interpreter. | The command palette offers **Python: Select Interpreter**. |
| uv | Creates the Python environment and runs exercises. Follow the [installation instructions for your OS](https://docs.astral.sh/uv/getting-started/installation/), then reopen the terminal. | `uv --version` prints a version. |
| Python 3.13 | Executes the scripts. uv can download it when creating `.venv`; no separate system Python installation is required. See [Python installation with uv](https://docs.astral.sh/uv/guides/install-python/). | After the setup below, `uv run python --version` prints Python 3.13.x. |
| Git | Local version history. Follow [Installing Git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git) for your OS, then reopen the terminal. | `git --version` prints a version. |

Create a `gcp_workshop` folder or obtain a copy of these workshop files, then
open that folder using **File → Open Folder**. No existing GitHub repository is
required. The commands below run in the integrated terminal in this folder.
If a command is not found, complete its installation and reopen the terminal
before continuing. Shell activation of `.venv` is not required with `uv run`.

Before the first commit, Git also needs an author name and email. Configure
these locally after `git init` with `git config user.name "YOUR_CHOSEN_NAME"`
and `git config user.email "YOUR_CHOSEN_EMAIL"`, replacing the placeholders
on your machine. These values appear in commits; choose an address you are
comfortable including in history (a GitHub-provided no-reply address is an
option). Do not paste account details into chat. See [first-time Git setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup).

An AI assistant is used for the collaboration exercise; use your available
assistant, without requiring both Copilot and Codex or another subscription.
GitHub account setup is needed only for step 5 below. A browser is sufficient
for the GitHub interface; the GitHub CLI is not required. Google Cloud accounts,
billing, `gcloud`, Docker, Terraform, Jupyter, and third-party Python packages
are not prerequisites for the first local scripts.

#### Phase 0 order

Follow this sequence. The detailed checkboxes below are the progress record;
this list explains the order rather than introducing another set of tasks.

1. Prepare the tools and local Python environment.
2. Complete the first response-time counting exercise.
3. Load synthetic CSV data, validate it, and calculate statistics. Practice
   asking AI for explanations and checking its suggestions during this work.
4. Practice local Git: status, staging, commits, branches, diffs, and AI review.
5. Set up GitHub when ready; publish the learning repository and practice a
   pull request and review before merging.
6. Cover the remaining orientation concepts in **Learn**: cloud resources,
   identities, billing, and experiment versus workflow versus production.
   Introduce notebooks conceptually, record dependencies in a uv project,
   then complete the first local notebook lab.
7. Review the exit checks. Unchecked means pending or not yet confirmed, not
   necessarily failed. Do not repeat completed exercises just to fill a box.

#### Local Python setup

- [x] Complete the setup checks below, including selecting the VS Code interpreter.

Open the `gcp_workshop` folder in VS Code and choose **Terminal → New Terminal**.
The interpreter is the program that runs your Python code. A virtual
environment gives this project its own place to install Python packages.
The first script uses only built-in Python features.

1. Run `uv --version`. Expect a line starting with `uv` and a version
   number. If the command is missing, install uv for your operating system,
   open a new terminal, and repeat the check.
   [Install uv](https://docs.astral.sh/uv/getting-started/installation/)
2. For a checkout of this repository with `pyproject.toml` and `uv.lock`, run
   `uv sync --locked --python 3.13` to create or synchronize `.venv` from the
   recorded dependencies. Do not initialize a second project. When following
   the original exercise in an empty folder without project metadata, use
   `uv venv --python 3.13`; dependency declaration comes before the notebook lab.
   uv can download Python if needed, so initial setup may require internet.
   The manifest allows Python 3.13 or newer; these lessons are verified on 3.13.
3. Run the command below. It should print a path inside this workshop's
   `.venv` and then `True`. Use `uv run` from this folder to run each
   exercise. It selects the environment even in a new terminal.

   ```sh
   uv run python -c "import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)"
   ```

4. To use the editor's Run button, open a Python file. In the VS Code
   Command Palette, choose **Python: Select Interpreter** and select the
   interpreter inside the same `.venv`. If the command is missing, install
   or enable Microsoft's **Python** extension.
   [Python environments in VS Code](https://code.visualstudio.com/docs/python/environments)

#### First local exercise

- [x] Complete the response-time counting exercise (`> 100` and `>= 100`).
  Confirmed complete by the learner.

A service recorded four response times in milliseconds. How many exceeded
100 ms? Predict the count first. Open `latency.py` in the workspace folder.
If you're starting from an empty folder, save the following as `latency.py`.

```python
response_times_ms = [80, 100, 120, 160]
slow_count = 0
for duration in response_times_ms:
    if duration > 100:
        slow_count += 1

print(slow_count)
```

For the original `> 100` example above, run `uv run latency.py` and expect `2`.
The repository's completed `latency.py` already uses `>= 100` and prints `3`.
With the file open in VS Code, choose **Run Python File
in Terminal** and check that you get the same count. Change the question to
“how many took **at least** 100 ms?” Adjust the comparison and run it again.
You should now see `3`. Check for yourself which measurement changed the count. In Phase 3
you can express the same rule as a SQL filter in BigQuery.

#### GitHub preparation — Phase 0, step 5

This setup and the first PR are complete for the current learner. The following
instructions are retained as a reference for that exercise, not a request to
create another repository, re-add a key, or repeat the PR.

Required for this step: an existing GitHub account, a browser, internet access, and
two-factor authentication (2FA). The learner confirmed the account exists.
Follow GitHub's [2FA setup instructions](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication).
Verify in account Settings → Password and authentication that 2FA is enabled;
keep recovery codes private and outside this repository.

Use the existing local workshop and Git installation in the same environment
as earlier exercises. No new installation is needed for browser repository
creation; GitHub CLI and GitHub Desktop are optional and not required.
For subsequent local steps, `git --version` should print a version,
`git status --short --branch` should identify the current branch, and
`git remote` should now print `origin`; `git remote -v` should show
`git@github.com:krystianfranus/gcp_workshop.git` for fetch and push.

Before verification, add the existing public key through GitHub Settings →
SSH and GPG keys → New SSH key, selecting **Authentication Key**.
Use the browser and existing Linux environment; no additional tools are required.
Locate public-key files with `ls ~/.ssh/*.pub` (expect one or more `.pub` paths).
Open the chosen `.pub` file locally and copy its complete line into GitHub's
Key field; use a recognizable title such as `hp-victus`. Never copy the private
file without `.pub`, or paste key contents into chat. Verify the new entry
appears in GitHub's SSH key list. Follow the [official key addition guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account).

For SSH verification, use the existing SSH client and configured key in the
learner's terminal; no new key or installation is required at this step.
`ssh -V` should print the client version. Run `ssh -T git@github.com`:
expect a greeting with your GitHub username and successful authentication,
followed by a notice that GitHub provides no shell access (exit code 1 is
expected). Follow the [official SSH test guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection).
If prompted to trust the host, compare the fingerprint with the official
guide before accepting. Enter any key passphrase only in the local prompt.
This verifies authentication, not repository write permissions.

The learner created a public repository and explicitly chose to keep it public.
For this exercise, use an empty repository named `gcp_workshop` under your personal
account using GitHub's [repository creation instructions](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository).
Do not initialize a README, .gitignore, or license: this workshop already has
local history. Verify the resulting page shows **Public** and the empty
repository setup instructions. This browser step does not upload local files.
Before a later push, review tracked files/history and document the selected
authentication setup using the [existing-code guide](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github).
Never put authentication tokens in commands, files, or chat. Push and merge
still require the learner's explicit request.

For the pull request exercise, use the existing browser and GitHub account;
no additional installation is needed. Both branches must be published.
`git branch -vv` should show `origin/main` and `origin/improve-output` as
their upstreams. On GitHub, select base `main` and compare `improve-output`,
following the [official pull request guide](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request).
Review the comparison, enter a title and description, and create the pull
request. Expect an **Open** pull request with a number and a **Files changed**
tab. Review that tab before merging; merging is a separate step.
After review, use **Create a merge commit** → **Merge pull request** →
**Confirm merge** in the browser. Expect the PR status to change to **Merged**.
This preserves the existing commits and adds a merge commit; see the
[official merge guide](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-a-pull-request).
Before switching branches locally, preserve uncommitted work. Synchronize local
`main` after merging; this was completed for the first PR, as recorded below.

#### Rest of Phase 0

**Learn**

- What cloud computing changes: on-demand resources, managed services,
  regions, quotas, responsibility boundaries, and usage-based billing.
- The difference between a Google account, a Cloud Identity identity, a
  billing account, and a Google Cloud project.
- Basic terminal use, files and folders, Git, Python environments, and
  notebooks.
- GitHub repositories, branches, commits, pull requests, and the difference
  between a local Git repository and its remote copy.
- How AI coding assistants use provided context, and why plausible output
  still needs review and execution.
- The difference between an experiment, a repeatable workflow, and a
  production service.

**Do**

- [x] In the environment you verified above, write a small notebook or script
  that loads synthetic data, checks it, and calculates summary statistics.
  Completed: CSV loading, data validation, and summary statistics in
  `analyze_latency.py`; confirmed by the learner, including invalid-data checks.
- [x] Use an AI assistant as a learning partner from this first exercise. Start
  by asking one to explain a concept or propose an approach; then write or
  request one small change and inspect it before running it.
- [x] Practice local Git: verify installation, initialize the repository, and
  use `status`, `diff`, `add`, `commit`, and a named branch.
  Completed on `improve-output`, including commits `cae1f7d` and `3049ac2`.
- [x] Set up a GitHub account. Confirmed by the learner.
- [x] Enable or confirm two-factor authentication on GitHub. Confirmed by the learner.
- [x] Create a learning repository on GitHub. Confirmed by the learner;
  public visibility explicitly chosen instead of private. Learner confirmed it was created empty.
- [x] Connect the local remote. `origin` added and verified with `git remote -v`.
- [x] Generate an SSH key locally. Existing key confirmed by the learner.
- [x] Add the existing public SSH key to the GitHub account. Confirmed by the learner.
- [x] Verify GitHub SSH authentication. Successful terminal test confirmed by the learner.
- [x] Review files and history before publication. Confirmed by the learner.
- [x] Commit the GitHub setup and review progress updates in `LEARNING_PATH.md`.
  Confirmed by the learner and verified as commit `e173999`.
- [x] Push the learning history. Learner confirmed both branches were pushed;
  local upstream tracking verified for `main` and `improve-output`.
- [x] Make and commit a small change on a feature branch (`improve-output`).
- [x] Open a pull request from `improve-output` into `main`. Confirmed by the learner.
- [x] Review the pull request diff before merging. Confirmed by the learner.
- [x] Merge the reviewed pull request into `main` on GitHub. Confirmed by the learner;
  merge commit `fa3dfc9` fetched from GitHub.
- [x] Synchronize local `main` after merging, preserving local progress updates.
  Updated to `origin/main` with fast-forward; tracker changes restored from stash.
- [x] Ask an AI assistant to review a proposed diff without editing it. Compare
  its findings with your own review and run the relevant checks yourself.
  Completed: review of `3049ac2`; label-only change, no issues found.
  Learner confirmed this step complete; script execution was confirmed earlier.
- [x] Learn the term cloud resource, including a virtual machine. Confirmed by the learner.
- [x] Learn the term project and distinguish it from a GitHub repository.
  Learner confirmed understanding and reading the official documentation subsection.
- [x] Learn the term region. Learner correctly identified the nearer region
  as generally favorable for lower network latency.
- [x] Learn the term API. Learner confirmed that a program can use an API
  without clicking buttons in a browser.
- [x] Learn the term IAM. Learner correctly identified that using an API
  does not bypass access permissions.
- [x] Learn the term bucket. Learner correctly distinguished an uploaded
  object from the bucket containing it.
- [x] Learn the term dataset. Learner correctly identified a table within
  a BigQuery dataset.
- [x] Learn the term service account. Learner confirmed understanding after
  a training-job example distinguishing the user's permissions from the
  runtime service account's permissions.
- [x] Learn the term container. Learner correctly identified that an image
  does not execute computations before being run. Docker practice remains in Phase 6.
- [x] Learn the basic relationship between billing accounts and projects.
  Learner correctly identified that two projects do not require two billing accounts.
- [x] Distinguish a personal Google account from a Cloud Identity-managed identity.
  Learner correctly identified that a managed identity does not automatically
  grant permission to delete resources.
- [x] Understand managed services and responsibility boundaries. Learner
  correctly identified that the customer decides whether to share stored data publicly.
- [x] Understand on-demand resources. Learner correctly identified that
  finishing a script does not automatically delete its virtual machine.
- [x] Understand usage-based billing. Learner correctly identified that
  closing the browser does not stop charges for a VM that remains running.
- [x] Understand quotas and distinguish them from budgets.
  Learner correctly identified that an alerts-only budget does not automatically
  stop a running VM when spending reaches the budget amount.
- [x] Understand notebooks conceptually, followed by the local notebook lab below.
  Learner correctly identified that editing a cell without running it does not
  update the variable stored in the kernel.
- [x] Install the local notebook tools and verify the terminal import of ipykernel.
  Learner confirmed the Jupyter extension and package setup works; ipykernel
  7.4.0 was also observed in `.venv`. Kernel selection was verified separately below.
- [x] Distinguish built-in modules, direct dependencies, transitive dependencies,
  editor extensions, and system tools.
  Layers covered during the dependency walkthrough; learner correctly identified
  that locked synchronization restores Python packages, not VS Code extensions.
- [x] Inventory the existing environment and declare direct dependencies in
  `pyproject.toml`; generate and inspect `uv.lock`.
  Environment tree inspected; learner confirmed initialization and dependency
  addition. Both files verified, with ipykernel 7.4.0 in the dev group.
- [x] Synchronize from the lockfile and verify the existing scripts and ipykernel.
  Learner confirmed successful locked synchronization and the expected results
  from the ipykernel version check and both scripts.
- [x] Select the notebook kernel and verify it uses the project's `.venv`.
  Learner confirmed the interpreter, working directory, and CSV existence
  checks; the saved notebook contains the environment verification cell.
- [x] Add a Markdown description and run the CSV loading cell in the first
  local notebook. Learner confirmed completion; saved cells inspected.
- [x] Add and run notebook cells for data validation and summary statistics.
  Learner confirmed completion; saved validation and statistics code inspected.
- [x] Restart the kernel and run all cells in order; verify the same results.
  Learner confirmed successful Restart and Run All with the expected results.
- [x] Distinguish an experiment, a repeatable workflow, and production.
  Learner correctly identified that scheduling a learning notebook does not
  by itself make it a production system.

Saving a glossary in personal notes is optional.

#### Dependency management — before the first local notebook

Declare dependencies when introducing the first third-party Python package.
The current learner completed migration from an ad hoc ipykernel installation;
`pyproject.toml` and `uv.lock` now exist. On a fresh checkout, use step 3 to
restore the environment rather than repeat initialization in step 2.
No additional package manager or cloud account is needed.
Use the existing uv, Git, terminal, and Python 3.13 environment in
the repository root. `uv --version` must print a version. Official references:
[uv projects](https://docs.astral.sh/uv/guides/projects/),
[managing dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/),
and [locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/).

Understand the separate layers:

| Layer | Current examples | Where it is recorded |
| --- | --- | --- |
| Python standard library | `csv`, `pathlib` | Included with Python; do not install separately. |
| Direct Python dependencies | `ipykernel` for notebook execution | `pyproject.toml`, with development tools in the `dev` group. |
| Transitive Python dependencies | Packages required by ipykernel, such as traitlets | Resolved automatically and recorded with exact versions in `uv.lock`. |
| Installed environment | Local copies of Python packages | `.venv`; ignored by Git and reconstructed from project files. |
| Editor extensions | Python, Pylance, Python Debugger, Jupyter, GitHub Pull Requests | Tool requirements in this plan; not Python dependencies. |
| System tools | VS Code, Git, uv, Python | Setup instructions and version checks in this plan. |

`pyproject.toml` states what the project needs; `uv.lock` records the resolved
versions, including dependencies of dependencies. A package inventory shows
what is installed now, not why or who installed it. Do not copy every installed
package into the direct-dependency list. Use these two project files as the
dependency source of truth rather than maintaining a second requirements list.

Commands below assume the learner's Linux/WSL shell. For a native Windows
environment, the explicit interpreter path is `.venv\Scripts\python.exe`
instead of `.venv/bin/python`; `uv run` avoids that platform-specific path.

1. Inspect before migrating:

   ```sh
   uv pip list --python .venv/bin/python
   uv pip tree --python .venv/bin/python
   ```

   Expect package names and versions, then their dependency relationships.
   Identify ipykernel and investigate any packages unrelated to the known
   exercises before synchronization. The original scripts use only the standard
   library. Do not infer installation history solely from this inventory.
2. With no existing `pyproject.toml`, initialize a minimal project in the
   repository root and record the already verified kernel version:

   ```sh
   uv init --bare --python 3.13
   uv add --dev "ipykernel==7.4.0"
   ```

   If a project file already exists, inspect it instead of reinitializing.
   The exact ipykernel pin preserves the version verified in this learning
   environment; it can be deliberately updated later. Network access may be
   needed. Expect `pyproject.toml` and `uv.lock`; inspect any other generated
   files with `git status --short`. Adding dependencies can modify `.venv`.
3. Review the project definition and lockfile, then run:

   ```sh
   uv sync --locked
   uv tree --locked
   uv run --locked python -c "import sys, ipykernel; print(sys.executable); print(ipykernel.__version__)"
   uv run --locked latency.py
   uv run --locked analyze_latency.py
   ```

   Expect successful synchronization, a dependency tree including ipykernel,
   a `.venv` interpreter and version `7.4.0`, count `3` from latency.py, and
   the same CSV statistics as before. Exact synchronization removes packages
   not declared by the project, which is why the inventory comes first.
   A stale lockfile causes `--locked` to fail rather than silently updating it.
4. Inspect the Git diff. Project metadata and the lockfile belong in version
   control; `.venv` does not. Commit only when the learner requests it.

For subsequent labs, use `uv add PACKAGE` for a library used by the exercise,
`uv add --dev PACKAGE` for development tools, and `uv remove` (with `--dev`
when appropriate) to remove a direct dependency. Explain why each package is
needed before adding it. Use `uv tree` to inspect relationships and
`uv sync --locked` to restore the recorded environment. Review and verify
intentional upgrades separately. Avoid unrecorded pip or notebook `%pip`
installations in this project. The lockfile covers Python dependencies, not
datasets, editor extensions, or identical behavior on every operating system.

`uv run` is suitable for everyday development and already uses the lockfile.
`--locked` adds a consistency check: fail if the lockfile is missing or needs
updating, instead of changing it automatically. It still permits installing
recorded packages into `.venv`. New package releases alone do not invalidate
the lockfile. Use `--locked` for verification and later automated checks;
omitting it is not inherently a mistake. Synchronizing an existing environment
is not evidence that installation on a clean machine has been tested.

#### First local notebook — Phase 0, step 6

Purpose: turn the familiar response-time analysis into an interactive document,
then verify that it works without hidden state from earlier cell executions.
This is required practice, separate from the completed conceptual introduction.

Required: the existing VS Code, Microsoft Python extension, uv, Python 3.13
environment in `.venv`, and the repository's synthetic `response_times.csv`.
Add the **Jupyter** extension published by Microsoft (`ms-toolsai.jupyter`)
and the `ipykernel` Python package. Follow the official
[VS Code notebook setup](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
and [kernel selection guide](https://code.visualstudio.com/docs/datascience/jupyter-kernel-management).
See also [uv and Jupyter](https://docs.astral.sh/uv/guides/integration/jupyter/).
Use the same Linux/WSL environment as the scripts; install the extension in
that environment if VS Code prompts. Internet is needed for installation.
No Google account, cloud resources, billing, or additional hardware is required.
JupyterLab, a standalone Jupyter server, pandas, and plotting libraries are
not required for this first lab; later dependencies will be introduced separately.

1. Install the Jupyter extension in VS Code. Verify its Extensions entry is
   enabled and the command palette offers **Jupyter: Create New Jupyter Notebook**.
2. Complete the dependency-management lab above. The current learner already
   installed ipykernel once using `uv pip`; do not repeat that ad hoc installation.
   For a checkout with the project files, restore and verify the environment:

   ```sh
   uv sync --locked
   uv run --locked python -c "import sys, ipykernel; print(sys.executable); print(ipykernel.__version__)"
   ```

   Expect an interpreter path inside this repository's `.venv` and a version
   number, without an import error. Track dependencies through `pyproject.toml`
   and `uv.lock` after the migration.
3. Create a notebook and save it as `analyze_latency.ipynb` in the repository
   root. Select **Select Kernel → Python Environments** and this project's
   `.venv`. Verify in a code cell:

   ```python
   import sys
   from pathlib import Path

   print(sys.executable)
   print(Path.cwd())
   print(Path("response_times.csv").is_file())
   ```

   Expect the `.venv` interpreter, repository root, and `True`. If the working
   directory differs, correct it before loading data; do not assume paths are
   resolved relative to the notebook file.
4. Add a Markdown cell describing the analysis in English. Split the existing
   `analyze_latency.py` into cells for CSV loading, validation, and statistics.
   Keep the script intact. Replace its `Path(__file__).with_name(...)` with
   `Path("response_times.csv")`: interactive notebook cells do not provide
   the script's `__file__` variable.
5. Run the cells top to bottom and compare the measurements, count, average,
   minimum, and maximum with `.venv/bin/python analyze_latency.py`.
   Expect matching values.
6. Restart the kernel, then choose **Run All**. Expect the same results with
   no missing-variable errors. Explain why this checks for hidden execution
   order dependencies. Clear outputs before any later Git review; notebook
   outputs can contain local paths or data. Do not commit automatically.

Notebook learning continues in Phase 4 with exploration and reusable Python
functions, then in Phase 7 with Google Cloud notebook environments. The local
lab teaches the document/kernel distinction before adding cloud identity,
runtime lifecycle, and costs.

#### Optional notebook comparison — Phase 0, step 6 extension

Approved by the learner on 2026-12-04. Compare the existing Jupyter notebook
with `analyze_latency_marimo.py` using the same synthetic `response_times.csv`.
This does not reopen completed Phase 0 requirements. The learner chose marimo
in VS Code for local notebooks; retain Jupyter basics for `.ipynb` environments.
The optional introduction is now closed: the learner found further isolated
beginner exercises too simple and chose to continue learning marimo through
later curriculum labs. Preserve completed checks below; unconfirmed optional
items are explicitly skipped and do not block Phase 1.

Required: the existing Linux/WSL environment, uv, Python 3.13, the project
files, and a browser. Run commands from the repository root so the relative
CSV path resolves correctly. Internet is needed to download packages.
No account, cloud resources, billing, or cloud permissions are needed.
The VS Code marimo extension is optional; the browser editor is sufficient.
No pandas, SQL extras, or AI subscription is required.

Optional VS Code setup: install the official **marimo** extension,
identifier `marimo-team.vscode-marimo`, from the
[Marketplace](https://marketplace.visualstudio.com/items?itemName=marimo-team.vscode-marimo).
Keep the project in its existing Linux/WSL environment; when using WSL,
install the extension in that environment if prompted. Save browser edits and
stop the browser server with Ctrl+C before switching editors for this lab.
Open `analyze_latency_marimo.py`, then use the command palette action
**marimo: Open as marimo notebook**. Select the project's `.venv/bin/python`
with marimo installed; keep using the existing project environment rather than
creating a separate notebook sandbox. Verify that cells and outputs are shown
and executing the notebook produces average `115.00 ms` and slow count `2`.
Additional language/formatting extensions are optional, not prerequisites.

- [x] Open the existing marimo notebook as cells in VS Code.
  Learner confirmed the extension works; this does not separately confirm all
  environment verification commands or output comparisons.

##### Beginner practice — creating a code cell (optional Phase 0 extension)

Required setup: the VS Code extension and project environment described above,
with `analyze_latency_marimo.py` open as a notebook. No new installation,
account, dependency, or cloud resource is needed. The official extension
installation link and verification steps are in the preceding setup section.

- [x] Add a code cell at the end of the notebook, enter
  `print("My first marimo cell")`, and run that cell using its run button.
  Expect `My first marimo cell` in its output. A cell is an individually
  executable section of the notebook; its output is the result displayed
  after execution, not another code cell.
- [x] Change the message to `My first edited marimo cell`, run the cell again,
  and save with Ctrl+S. Expect the updated message in the output.

##### Beginner practice — Markdown description (optional Phase 0 extension)

Use the same open notebook, VS Code extension, and project `.venv` as above;
no new tools, accounts, or packages are required. The existing import cell
provides `import marimo as mo`; do not duplicate that import in another cell.
See the official [Markdown output guide](https://docs.marimo.io/guides/outputs/).

- [x] Add a code cell containing the following, run it, and save with Ctrl+S:

  ```python
  mo.md("""
  ## About the data

  This notebook analyzes **synthetic response times**.
  All durations are measured in milliseconds.
  """)
  ```

  Expect a heading and bold text instead of literal `##` and `**` markers.
  Markdown is plain text with formatting markers. `mo` is the existing alias
  for the marimo library, `md` renders Markdown, and triple quotes delimit a
  multiline Python string. Unlike `print`, this displays formatted content.

##### Beginner practice — dependent cells (optional Phase 0 extension)

Use the same VS Code marimo notebook and project environment; no additional
installation or account is required. Keep automatic execution enabled, as in
the completed threshold exercise. See the official
[reactive execution guide](https://docs.marimo.io/guides/reactivity/).

- [x] Add and run a code cell with `example_duration_ms = 250`.
  Add a separate cell with `print(example_duration_ms / 1000)` and run it.
  Expect `0.25`, the duration in seconds. Change `250` to `500` in the first
  cell and run only that cell; expect the second cell to display `0.5`
  automatically. Save the notebook. The second cell depends on the first
  because it reads the variable defined there. Define this variable in only
  one cell; the second cell reads it without assigning it again.

##### Beginner practice — duplicate definitions and deleting a cell (optional Phase 0 extension)

Use the same VS Code marimo notebook and project environment, with the
completed `example_duration_ms = 500` cell and its dependent output cell.
No additional tools, installation, accounts, or cloud resources are needed.
The execution guide linked above documents the unique global-name rule.

- [x] Add a temporary code cell containing `example_duration_ms = 900`.
  Attempt to run it and observe a duplicate-definition error naming
  `example_duration_ms`. Exact diagnostic wording depends on the editor.
  Reading a variable in multiple cells is allowed; defining the same global
  variable in multiple cells is not, regardless of execution order.
- [x] Delete only that temporary cell using its delete action. Keep the
  original `example_duration_ms = 500` cell. Rerun the original and dependent
  output cells if necessary; expect no duplicate error and output `0.5`.
  Save with Ctrl+S. This also practices removing a notebook cell.

##### Beginner practice — runtime error and recovery (optional Phase 0 extension)

Use the same VS Code marimo notebook, project environment, and existing
conversion cell `print(example_duration_ms / 1000)`. Keep the input at `500`.
No additional dependencies, accounts, installation, or cloud resources are
required. This exercise uses Python's built-in arithmetic and exceptions.

- [x] Temporarily change the conversion cell to
  `print(example_duration_ms / 0)` and run it. Expect `ZeroDivisionError`:
  Python cannot divide a number by zero. Read the exception type and the
  failing line; a runtime error occurs while executing otherwise valid code.
- [x] Restore `print(example_duration_ms / 1000)`, rerun the cell, and save.
  Expect `0.5` and no division-by-zero error. No restart or reinstallation
  should be needed to fix this arithmetic error.

##### Beginner practice — threshold slider (optional Phase 0 extension)

Use the existing VS Code marimo notebook and project environment, including
the existing `mo` import. No new dependencies, installations, accounts, or
cloud resources are required. Follow the official
[interactive elements guide](https://docs.marimo.io/guides/interactivity/).

- [x] Add and run a new code cell:

  ```python
  threshold_slider = mo.ui.slider(
      start=0,
      stop=200,
      step=10,
      value=100,
      label="Slow response threshold (ms)",
  )
  threshold_slider
  ```

  Expect a slider with range 0–200, increments of 10, and initial value 100.
  Move it, then return it to 100 and save. The last expression displays the
  control; creating it alone does not connect it to the existing count.
- [x] In the existing threshold cell, replace `threshold_ms = 100` with
  `threshold_ms = threshold_slider.value` and run it. Do not define
  `threshold_ms` in another cell. The UI element is created in one cell and
  its value read in another. Move the slider to 100, 120, and 200; expect slow
  counts 2, 1, and 0 respectively, with average 115.00 unchanged. Restore 100
  and save.
- Skipped (optional): Update the notebook's introductory description to explain
  the slider. This was not needed to complete the Phase 0 exercise.

- **Skipped (optional):** Build a separate independently authored beginner notebook — skipped
  (optional, by learner choice). Practice independent notebook work in later
  data-analysis and ML labs instead. Document preparation before those labs.

Setup follows the official [marimo installation guide](https://docs.marimo.io/getting_started/installation/)
and [quickstart](https://docs.marimo.io/getting_started/quickstart/).
Marimo is recorded in the existing development dependency group and lockfile.
The initial addition uses `uv add --dev marimo`; for this prepared checkout,
restore the recorded environment instead:

```sh
uv sync --locked
uv run --locked marimo --version
uv run --locked python -c "import sys; from pathlib import Path; print(sys.executable); print(Path('response_times.csv').is_file())"
```

Expect a marimo version, an interpreter inside this project's `.venv`, and
`True`. If any check fails, resolve it before opening the notebook.

- **Skipped (optional):** Run the setup verification commands above and check their expected outputs
  — skipped (optional comparison; separate command checks not confirmed).
- [x] Open `uv run --locked marimo edit analyze_latency_marimo.py`.
  The terminal starts a local server; open the local URL it prints if the
  browser does not open automatically. Expect editable code cells and outputs.
  Learner confirmed seeing the code and average `115.00 ms` in the browser.
- **Skipped (optional):** Compare baseline results with the existing Jupyter notebook or
  `uv run --locked python analyze_latency.py` — skipped (optional; direct
  comparison not confirmed, although expected marimo outputs were confirmed).
  Reference results: measurements `[80, 100, 120, 160]`,
  count `4`, average `115.00 ms`, minimum `80 ms`, maximum `160 ms`.
  The additional threshold cell starts at `100`; strictly greater (`>`) means
  there are `2` slow responses. Exactly `100` is not counted.
- [x] In the browser editor, change only `threshold_ms = 100` to
  `threshold_ms = 200`, then run that cell using its run button.
  In the default automatic execution mode, the dependent count becomes `0`
  without manually running its cell. The independent average stays `115.00 ms`.
  Restore `100` and run the cell again; expect `2`.
- [x] Save the notebook, stop the local server with Ctrl+C, and run
  `uv run --locked python analyze_latency_marimo.py` from the repository root.
  Expect the same baseline statistics and slow count `2` after restoring `100`.
  Learner confirmed all listed script outputs, including average `115.00 ms`
  and slow count `2`.
- [x] Decide whether to use marimo for future local notebooks or retain Jupyter
  as the main tool. A short chat confirmation is enough; no written recap.
  Learner chose marimo, completed the practical introduction above, then chose
  to continue developing notebook skills within later labs and move to Phase 1.

Reactive execution means marimo tracks which cells depend on variables from
other cells. Each global variable is defined in one cell; names beginning
with `_` are local to a cell. Loading and validation share a cell here so
statistics cannot run on data that failed validation. The editor manages the
`@app.cell` wrappers and function arguments in the saved Python file; learning
decorators is not a prerequisite for this exercise.
See [execution rules and limitations](https://docs.marimo.io/guides/reactivity/).
External file changes and mutations of objects are not automatically tracked
like reassignment of a variable; rerun the loading cell after changing the CSV.
Reactivity alone does not guarantee reproducible external data or random results.

Cleanup: stop the local server; no cloud cleanup is needed. Before any future
commit, inspect `git status` and exclude generated session/output files.
Keep the original Jupyter notebook as the comparison reference.

**Exit check**

These are self-checks at the end of the phase, not additional written reports.
Only confirmed abilities are marked complete; remaining checks are pending.

- [x] You can run your Python code from VS Code and from a terminal.
- [x] You can explain how a local commit differs from a GitHub push and pull
  request.
  Learner correctly distinguished local commit, push to origin, and a pull
  request for branch integration; clarified that opening a PR does not merge it.
- [x] You can explain one AI-generated suggestion you accepted, changed, or
  rejected, and why.
  Learner challenged ad hoc package installation and explained that recording
  dependencies with the project makes setup reproducible for new collaborators.
- [x] You can explain why a cloud project is not the same thing as a billing
  account.
  Learner distinguished separate projects from shared billing; clarified that
  a billing account covers linked projects and is not their IAM parent.
- [x] You know where to look for Python, Git, and VS Code versions on your machine.
  Learner supplied the three version commands; clarified that
  `uv run --locked python --version` checks this project's interpreter, while
  bare `python --version` checks the interpreter selected by the shell.

**Useful starting points**

- [Google Cloud: Get started](https://cloud.google.com/docs/get-started)
- [Set up a local development environment](https://cloud.google.com/docs/get-started/developer-environment)
- [Python tutorial](https://docs.python.org/3/tutorial/)
- [Git: Getting started](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)
- [GitHub: Best practices for repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)
- [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans)
- [Codex IDE extension](https://developers.openai.com/codex/ide/)

<a id="phase-1"></a>

### Phase 1 — Account, billing awareness, and the resource model

**Typical duration:** 1–2 weeks  
**Cloud account required:** Yes, when you are ready to start cloud labs

#### Preparation — terms review before signup

Required: a browser and internet on the existing computer; no installation,
Google Cloud account, CLI, or permissions are needed for this reading task.
Open the official [Free Trial and Free Tier terms](https://docs.cloud.google.com/free/docs/free-cloud-features).
Verification is browser-based: the page should display the Free Trial,
eligibility, signup, restrictions, and Free Tier sections; no terminal command
is needed. No resources are created, costs incurred, or cleanup required.

Reviewed on 2026-12-04: eligible new users receive $300 for 90 days. The
non-billable Free Trial does not automatically become a paid account; manual
upgrade enables charges for uncovered usage. Signup requires a valid payment
method and may place a temporary authorization hold. Free Tier means specified
monthly allowances for selected products, not unlimited free cloud use.
Credit exclusions apply: the current terms exclude Gemini platform (formerly
Gemini Enterprise Agent Platform / Vertex AI) for signups or paid upgrades
on or after 2026-11-16, as well as Gemini API in AI Studio costs.
Recheck terms before signup and each cloud lab. The learner decides when to
register; payment information is entered only on Google's site.

Expected result: distinguish the time-limited trial credit from monthly free
allowances and understand when paid usage becomes possible. On 2026-12-04 the
learner requested an assistant summary instead of independent reading; the
summary was supplied with a Free Trial recommendation and a later optional
paid upgrade. The learner accepted this route and requested signup instructions.
Registration and trial verification were subsequently confirmed. Basic knowledge reported by the
learner does not complete the Phase 1 practical tasks or exit checks.

#### Preparation — Free Trial registration

Required: a browser with internet, a Google account with an email address,
and a supported valid payment method entered only on Google's site. Use the
existing computer; no CLI, extension, or package installation is required.
If needed, follow [Google account creation](https://support.google.com/accounts/answer/27441).
Use the [official signup FAQ](https://cloud.google.com/signup-faqs) and
[Free Trial entry page](https://cloud.google.com/free). Confirm eligibility:
no earlier trial and no prior paying use of Google Cloud, Maps Platform, or
Firebase. Select the correct identity and accurate country/profile details.
Review the offer before confirming Free Trial, not paid-account activation.

Signup creates a trial billing account, a payments profile, and an initial
project (documented defaults: My Billing Account and My First Project).
The registering identity receives administrative access; no existing cloud
IAM role is required for this personal signup. Do not deploy tutorial resources.
Trial usage consumes credit according to service pricing; this step deploys
no workloads. Payment verification may place a temporary authorization hold.
Paid upgrade is deferred. No resource cleanup is needed for this signup-only
step; if abandoning the trial, use the official
[billing closure instructions](https://docs.cloud.google.com/billing/docs/how-to/close-or-reopen-billing-account).
Without upgrade, trial expiry stops resources and later deletes trial resources.

Verification: in Console → Billing → account overview, expect Free Trial
status and remaining credit/time (initial offer: $300 and 90 days). Labels may
vary by language. No terminal command is needed. The learner confirmed this
verification; the existing project's billing link and budget are covered below.

#### Preparation — verify the existing learning project

The learner confirmed that signup created `My First Project`; this replaces
previous instructions to create `gcp-workshop`. The learner selected the
existing project and confirmed its link to the trial. Renaming was not needed.

Required: the existing browser, internet, and the same Google identity and
verified Free Trial billing account. No installation or CLI command is needed.
Follow [project billing](https://docs.cloud.google.com/billing/docs/how-to/modify-project).
Select `My First Project` in the top bar, then open Billing to inspect the
linked account and its Free Trial status. Use existing project/billing viewing
access; if denied, report the error rather than changing IAM roles.
Expected result: the selected project is linked to the existing trial account.
If no account is linked, report that state before continuing.

This step is read-only: no new resources, billing changes, API enablement,
costs, or cleanup. Keep the existing project for subsequent learning tasks.
Future compute, storage, and queries may consume credit or incur charges
according to service terms and account status. Paid upgrade remains deferred.

#### Preparation — monthly budget alerts

Required: the existing browser, internet, Google identity, and trial billing
account linked to `My First Project`. No installation or CLI command is needed.
Official [budget instructions](https://docs.cloud.google.com/billing/docs/how-to/budgets)
were reviewed on 2026-12-04. Use existing Billing Account Administrator access
(or Billing Account Costs Manager); do not change IAM if access is denied.

Proposed exercise: Billing → Budgets & alerts → Create budget; choose
alerts-only if offered. Name: `learning-monthly-alerts`. Period: monthly;
scope: all projects and all services on this personal learning billing account,
without label filters. Under **Savings**, leave **Savings programs** selected.
Expand **Other savings**, deselect **Promotions** specifically, and leave
Free Tier and other intended savings selected. Google Cloud classifies
promotional credits under **Other savings**, not **Savings programs**; see the
official [budget scope documentation](https://docs.cloud.google.com/billing/docs/how-to/budgets#budget-scope).
This changes budget calculations only, not the credit actually applied to the bill.
Suggested specified target: 20 PLN if displayed currency is PLN, or 5 USD if
USD; these are conservative teaching thresholds, not an exchange-rate claim
or an authorized spending allowance. For another currency, agree a target
before saving. Actual-spend alerts: 50%, 90%, 100%. Enable email to billing
administrators/users; verify the learner is a recipient through their billing
role. No Pub/Sub, Monitoring channels, or automation needed.

Scope/cost: creates one budget configuration; deploys no billable workload and
requires no trial upgrade. Alerts do not cap spending or stop resources, and
usage reports/notifications can be delayed. No deliberate spending to test it.
Verification: after Finish, reopen the saved budget and check scope, currency,
amount, excluded Promotions, thresholds, and email delivery option. Initial
zero spend is expected for an unused account; no immediate email is required.
Keep the budget for later labs. If no longer needed, delete only this budget
from Budgets & alerts; deletion removes alerts, not underlying resources or costs.
Created on 2026-12-04. The learner reviewed settings before saving and
confirmed creation; the saved budget has not been reopened post-creation.
The earlier guidance incorrectly said to deselect **Savings programs** and
leave **Other savings** selected. The saved budget may therefore include Free
Trial promotional credits in its cost calculation. Reopen it and verify or
correct these Savings filters before relying on its thresholds.

**Learn**

- A project contains service resources. In an organization, optional folders
  can group projects. Linking a project to a Cloud Billing account determines
  which account pays for its usage. [Cloud Billing overview](https://docs.cloud.google.com/billing/docs/concepts)
- Why APIs must be enabled and why permissions should be narrow.
- The difference between a billing budget and a spending cap.
- How regions and quotas affect the resources you can create.

**Do**

- [x] Review current Free Trial and Free Tier terms through the assistant's
  sourced summary, as requested by the learner (2026-12-04).
- [x] Choose Free Trial initially, with paid upgrade only when needed.
  Learner accepted this route and requested registration instructions (2026-12-04).
- [x] Complete Free Trial registration and verify status, credit, and expiry
  in the billing overview. Learner confirmed the step works (2026-12-04).
  Paid upgrade remains deferred.
- [x] Switch the Google Cloud interface to English (learner confirmed success).
- [x] Confirm a personal project exists: learner identified the automatically
  created `My First Project`, correcting the earlier report of no projects.
- Not applicable: manually create another learning project; use the existing
  empty personal project instead.
- [x] Select `My First Project` and verify its link to the Free Trial billing
  account. Learner explicitly confirmed the association (2026-12-04).
- [x] Add a billing budget with conservative alert thresholds and learn what it
  does **not** do. Learner confirmed creation on 2026-12-04; it sends actual-spend
  email alerts at 50/90/100% and does not cap or stop spending.
- [ ] Reopen `learning-monthly-alerts` and verify its Savings filters. Include
  Savings programs; under Other savings, exclude Promotions while retaining
  Free Tier and other intended savings. The previous chat guidance confused
  these categories; see the official budget scope documentation above.
- [x] Inspect the project, enabled APIs, IAM page, quotas, and billing reports in
  the Console without creating unnecessary services. Saw 23 enabled APIs, IAM
  roles inherited from the recognized organization, and the quota list. The
  current-month report showed no recorded costs and insufficient history to
  forecast; billing data may be delayed.
- [ ] Install the Google Cloud CLI (`gcloud`) and the Cloud Code extension if
  useful. Confirm the selected account and project before running commands.

**Exit check**

- [ ] You can identify which project a command or Console action targets.
- [x] You can find the billing account, budget, IAM page, and enabled APIs.
- [x] You understand that budget alerts are notifications, not a hard spend limit.

**Useful starting points**

- [Free Trial and Free Tier terms](https://cloud.google.com/free/docs/free-cloud-features)
- [Install the Google Cloud CLI](https://cloud.google.com/sdk/docs/install)
- [Cloud Billing budgets and alerts](https://cloud.google.com/billing/docs/how-to/budgets)
- [Google Cloud resource hierarchy](https://cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy)
- [Quotas and system limits](https://cloud.google.com/docs/quotas/overview)

<a id="phase-2"></a>

### Phase 2 — Identity, authentication, and secure local development

**Typical duration:** 1–2 weeks

**Learn**

- IAM principals, roles, permissions, and the principle of least privilege.
- User identity versus service identity.
- Application Default Credentials (ADC), local development credentials, and
  workload identity in deployed environments.
- Why long-lived service account keys are risky.

**Do**

- [ ] Run `gcloud --version` in the terminal you will use for this lab. If it
  is missing, complete the CLI setup in Phase 1. Then authenticate locally
  using Google's documented ADC setup for development.
- [ ] Use a small read-only example or a dry-run to verify which identity is in
  use. Do not grant broad roles just to make an error disappear.
- [ ] Review `.gitignore` and confirm local environment files and credentials
  cannot accidentally be committed.
- [ ] Inspect IAM bindings and learn how to tell inherited access from project
  access.

**Exit check**

- [ ] You can explain which identity local code uses and how to inspect it.
- [ ] You can distinguish authentication (who are you?) from authorization (what
  can you do?).
- [ ] You can explain why a downloaded service-account JSON key should not be
  committed or shared.

**Useful starting points**

- [IAM overview](https://cloud.google.com/iam/docs/overview)
- [Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials)
- [Authentication overview](https://cloud.google.com/docs/authentication)
- [Service account best practices](https://cloud.google.com/iam/docs/best-practices-for-using-service-accounts)

<a id="phase-3"></a>

### Phase 3 — Cloud Storage and BigQuery foundations

**Typical duration:** 2–3 weeks

**Learn**

- Object storage versus a filesystem or relational database.
- Buckets, objects, locations, access controls, and lifecycle policies.
- BigQuery projects, datasets, tables, schemas, SQL, query processing, and
  query cost.
- The difference between storing raw files and querying structured data.

**Do**

- [ ] Start with BigQuery Sandbox or the current no-cost options, after checking
  their limits and restrictions.
- [ ] Query a public or synthetic dataset with small, bounded queries. Preview
  data and estimate bytes processed before running larger queries.
- [ ] Practice SQL: filtering, grouping, joins, null handling, window functions,
  and basic data-quality checks.
- [ ] Learn how Cloud Storage paths and BigQuery tables are named; document a
  simple raw/clean/analysis data layout.
- [ ] Only upload non-sensitive sample data. If a lab creates billable storage or
  tables, inspect the cleanup steps before starting.

**Exit check**

- [ ] You can explain which data belongs in object storage and which belongs in a
  warehouse table.
- [ ] You can write a query that checks row counts, nulls, duplicates, and a
  simple aggregate.
- [ ] You know how to inspect query size/cost and clean up lab data.

**Useful starting points**

- [BigQuery Sandbox](https://cloud.google.com/bigquery/docs/sandbox)
- [Load and query data in BigQuery](https://cloud.google.com/bigquery/docs/quickstarts/load-data-console)
- [BigQuery pricing](https://cloud.google.com/bigquery/pricing)
- [Cloud Storage overview](https://cloud.google.com/storage/docs/introduction)
- [BigQuery public datasets](https://cloud.google.com/bigquery/public-data)

<a id="phase-4"></a>

### Phase 4 — Data preparation and repeatable analysis

**Typical duration:** 2–3 weeks

**Learn**

- Data profiling, schema validation, missing values, duplicates, leakage, and
  train/validation/test splits.
- Python functions, parameters, return values, imports, and interpreting
  tracebacks, introduced through the existing analysis before extracting modules.
- Repeatability: stable inputs, explicit configuration, deterministic steps,
  useful logs, and tests.
- When to use SQL, local Python, a managed service, or a distributed data
  processing system.

**Do**

- [ ] Explore sample data in a notebook with tables and plots. Before the lab,
  document installation and verification for the selected data/plotting libraries.
- [ ] Refactor one existing analysis step into a function with explicit inputs
  and outputs; read an intentional failure's traceback and verify its correction.
- [ ] Extract reusable preparation functions into a `.py` module, import them
  from the notebook, and verify a clean-kernel Run All and script execution.
- [ ] Build a small local data-preparation script that reads a sample, validates
  its schema, produces a cleaned output, and records useful summary metrics.
- [ ] Add tests for expected schema, missing values, and a known transformation.
  Run them locally. Once you have a GitHub repository with Actions enabled,
  configure it to run the same command when a pull request is opened.
- [ ] Compare a transformation in SQL and Python; explain which is clearer and
  where it should run.
- [ ] Learn the purpose of Dataflow and Pub/Sub conceptually. Treat them as
  optional until a real workflow needs streaming or distributed processing.

**Exit check**

- [ ] You can rerun your preparation from a clean input and obtain a predictable
  result.
- [ ] You can identify at least one source of data leakage and explain how you
  would avoid it.
- [ ] You can state why the workflow needs (or does not need) a managed data
  processing service.

**Useful starting points**

- [BigQuery data quality introduction](https://cloud.google.com/bigquery/docs/data-quality-intro)
- [Dataflow overview](https://cloud.google.com/dataflow/docs/overview)
- [Pub/Sub overview](https://cloud.google.com/pubsub/docs/overview)

<a id="phase-5"></a>

### Phase 5 — Machine learning fundamentals and a local baseline

**Typical duration:** 2–4 weeks

**Learn**

- Problem framing: prediction target, unit of prediction, intended user, and
  what a useful result would mean.
- Baselines, features, leakage, appropriate metrics, class imbalance, and
  error analysis.
- Reproducibility: data version, code version, configuration, random seeds,
  and recording model evaluation.
- Why model quality, latency, explainability, and operating cost are all
  design constraints.

**Do**

- [ ] Choose a small public or synthetic dataset from a few candidate exercises;
  this is a learning choice, not the final capstone commitment.
- [ ] Define a simple baseline before trying a more complex model.
- [ ] In the new ML lab folder, run `uv init --bare --python 3.13` to start a
  project, then `uv add scikit-learn`. This records the dependency in
  `pyproject.toml` and the resolved package versions in `uv.lock`. Keep
  both with the lab so you can restore its environment with `uv sync --locked`.
  Before training, check that
  `uv run python -c "import sklearn; print(sklearn.__version__)"` prints a version.
  [Working on projects with uv](https://docs.astral.sh/uv/guides/projects/)
- [ ] Record the train/test method, metrics, and limitations in a short report.
- [ ] Check for leakage and compare at least one error slice (for example, a
  subgroup or range of input values), where appropriate.

**Exit check**

- [ ] You can explain why your chosen metric matches the exercise goal.
- [ ] You can compare the model with a simple baseline and discuss failure cases.
- [ ] Another person can rerun the analysis using your instructions.

**Useful starting points**

- [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html)
- [Google's Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [Google Cloud's ML glossary and guides](https://cloud.google.com/ai/docs)

<a id="phase-6"></a>

### Phase 6 — Containers and a first deployment

**Typical duration:** 2–3 weeks

**Learn**

- The difference between a notebook, a batch job, and an online prediction
  service.
- HTTP, request/response contracts, health checks, container images, and
  runtime configuration.
- Cloud Run as a serverless option for containerized services and jobs.
- Artifact Registry as a place to store container images.

**Do**

- [ ] Wrap the local baseline in a minimal, tested prediction API or batch
  program.
- [ ] Set up Docker or Podman and check that the engine responds to `docker info`
  or `podman info`. Build and run the container locally, then send it the
  same sample input you used to test the Python program.
- [ ] Read Cloud Run and Artifact Registry pricing and cleanup guidance.
- [ ] Deploy only after understanding which resources the deployment creates and
  how to remove them. Use a disposable learning project and a sample input.
- [ ] Inspect logs, test a health endpoint, and remove resources when done.

**Exit check**

- [ ] You can describe the request and response shape and test it locally.
- [ ] You can explain what is in the image and how the service gets configuration.
- [ ] You can find the deployed revision, logs, and associated resources, then
  verify cleanup.

**Useful starting points**

- [Cloud Run overview](https://cloud.google.com/run/docs/overview/what-is-cloud-run)
- [Deploy a Python service to Cloud Run](https://cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service)
- [Artifact Registry overview](https://cloud.google.com/artifact-registry/docs/overview)
- [Cloud Run pricing](https://cloud.google.com/run/pricing)

<a id="phase-7"></a>

### Phase 7 — Managed ML and MLOps concepts

**Typical duration:** 2–4 weeks  
**Cost gate:** Review live pricing and trial eligibility before enabling any
managed ML service.

You may see **Vertex AI**, **Gemini Enterprise Agent Platform**, or **Gemini
platform** in tutorials, product guides, and billing terms. Before trying a
paid exercise, identify the service in the ML guide and check whether trial
credit covers it for your signup or upgrade date.
[Machine learning guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning) · [Free Trial restrictions](https://docs.cloud.google.com/free/docs/free-cloud-features#during-the-free-trial)

**Learn**

- Managed training versus training locally or in a general-purpose container.
- Model and experiment tracking, artifact lineage, registered models,
  evaluation, deployment, and rollback.
- The distinction between a platform capability and a requirement for a
  particular project.
- Why a managed platform's convenience can bring additional cost and
  operational complexity.

**Do**

- [ ] First map your local workflow to the platform's documented concepts without
  creating a billable resource.
- [ ] Compare local Jupyter, Colab Enterprise, and Agent Platform Workbench:
  collaboration, runtime location, IAM, data access, customization, and costs.
  Older tutorials may call Workbench Vertex AI Workbench; verify current names
  using the [official notebook comparison](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/notebook-solution).
- [ ] Select a cloud notebook environment for a small practical lab. Before
  execution, document required tools, APIs, permissions, resources, current
  pricing and eligibility, verification results, and cleanup. Create resources
  only after the learner explicitly requests the specific action; if the lab
  is unsuitable, record it as skipped with the reason and retain local practice.
- [ ] Compare a simple Cloud Run deployment of your model with a managed model
  endpoint for the same hypothetical use case.
- [ ] If and only if a suitable low-cost or no-cost lab is available and the
  current terms are clear, run a small training/evaluation experiment.
- [ ] Record resource requirements, runtime, cleanup steps, and actual cost
  evidence for any cloud experiment.

**Exit check**

- [ ] You can explain when managed training or a model endpoint is justified.
- [ ] You can outline how data, code, model artifact, evaluation, and serving
  relate to each other.
- [ ] You have checked current pricing and eligibility before running managed ML.

**Useful starting points**

- [Gemini Enterprise Agent Platform: machine learning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning)
- [Platform training overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/overview)
- [Model Registry overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction)
- [Google Cloud pricing](https://cloud.google.com/pricing)

<a id="phase-8"></a>

### Phase 8 — Infrastructure as code and repeatable environments

**Typical duration:** 2–3 weeks

**Learn**

- Why infrastructure configuration belongs in version control.
- Terraform's configuration, plan, apply, state, and destroy lifecycle.
- Why state files, credentials, and environment-specific values need careful
  handling.
- The difference between a reproducible lab setup and a production landing
  zone.

**Do**

- [ ] Read Terraform concepts and Google's provider documentation before
  provisioning anything.
- [ ] Before the hands-on example, install the Terraform CLI and verify that
  `terraform version` prints its version. Start with a small local example
  or a reviewed plan. Do not apply a
  configuration until you understand every resource and its estimated cost.
- [ ] Keep secrets out of Terraform variables and Git. Learn how state should be
  stored and protected before using remote state.
- [ ] Practice reviewing a plan and documenting the exact cleanup operation.

**Exit check**

- [ ] You can read a plan and identify which resources it will create, change, or
  destroy.
- [ ] You can explain why state is sensitive operational data.
- [ ] You can reproduce a small environment from documented configuration.

**Useful starting points**

- [Terraform on Google Cloud](https://cloud.google.com/docs/terraform)
- [Terraform Google provider](https://registry.terraform.io/providers/hashicorp/google/latest/docs)
- [Terraform: workflow](https://developer.hashicorp.com/terraform/intro/core-workflow)

<a id="phase-9"></a>

### Phase 9 — CI/CD, observability, and operating safely

**Typical duration:** 2–4 weeks

**Learn**

- Unit tests, build checks, image publishing, deployment promotion, and
  rollback.
- Workload Identity Federation for CI rather than long-lived service account
  keys.
- Logs, metrics, traces, alerting, service health, and model-quality
  monitoring.
- Data access, retention, privacy, responsible ML, and incident basics.

**Do**

- [ ] Add a small automated test and lint/type-check step to the repository.
- [ ] Draw a deployment pipeline before configuring one. Use a non-production
  project and least privilege.
- [ ] Use pull requests and required status checks as the normal path for changes
  to the main branch. For a solo learning repository, the PR is still a useful
  review checkpoint; do not add branch rules that prevent you from learning
  or maintaining the repository.
- [ ] Read about Workload Identity Federation; do not put a cloud key in GitHub
  secrets as a shortcut.
- [ ] Create an operational checklist covering deploy, verify, rollback, cost
  review, and cleanup.
- [ ] Review data handling and document what should never be used in a learning
  project.

**Exit check**

- [ ] You can trace a code change from a test to a deployed revision.
- [ ] You can find the logs and metrics needed to troubleshoot a failed
  deployment.
- [ ] You can explain how the CI identity receives access without a stored
  private key.

**Useful starting points**

- [Cloud Build overview](https://cloud.google.com/build/docs/overview)
- [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation)
- [Cloud Logging overview](https://cloud.google.com/logging/docs/overview)
- [Cloud Monitoring overview](https://cloud.google.com/monitoring/docs)
- [Google Cloud Well-Architected Framework](https://cloud.google.com/architecture/framework)
- [Google Cloud security best practices](https://cloud.google.com/security/best-practices)

<a id="phase-10"></a>

### Phase 10 — Choose a capstone and complete the lifecycle

**Typical duration:** 4–8+ weeks, after the earlier exploration

We will choose the project together at this point, not before. Possible shapes
include:

- A tabular prediction workflow using a public dataset.
- A batch data-quality or forecasting workflow.
- A small analytics product with BigQuery and a clear reporting question.
- A text or image classification exercise using non-sensitive public data.
- A model-serving or model-monitoring demonstration.

These are examples, not requirements. We will select based on your interests,
skill level, learning value, data availability, and a cost plan.

**Capstone stages**

- [ ] Write a one-page problem brief: users, outcome, scope, data, exclusions,
   success measures, risks, and estimated costs.
- [ ] Build and evaluate a local baseline before choosing managed services.
- [ ] Design data storage and transformations; add validation and tests.
- [ ] Choose the simplest suitable runtime (local, batch, Cloud Run, BigQuery, or
   managed ML) and explain the choice.
- [ ] Version code and configuration; add a safe deployment process.
- [ ] Observe behavior, model quality, and costs; document rollback and cleanup.
- [ ] Present an architecture diagram, trade-offs, results, limitations, and
   lessons learned.

**Definition of done**

- [ ] A new learner can follow the README to reproduce the safe parts of the
  workflow.
- [ ] No credentials, private data, or unexplained infrastructure are committed.
- [ ] Tests and evaluation evidence are included.
- [ ] Cloud costs and cleanup are documented; deployed resources are either
  intentionally retained with consent or verified removed.
- [ ] The architecture is understandable, and every managed service has a reason
  for being there.

## Suggested workspace evolution

Keep the repository small at first. Add directories only when a lab needs
them. A possible shape later in the course:

```text
.
├── README.md
├── LEARNING_PATH.md
├── AI_WORKFLOW.md
├── AGENTS.md
├── .github/
│   └── copilot-instructions.md
├── labs/
│   ├── python-foundations/
│   ├── bigquery/
│   ├── data-preparation/
│   ├── ml-baseline/
│   └── deployment/
├── infra/                 # Only when infrastructure-as-code is introduced
└── notes/                 # Non-sensitive learning notes
```

Do not create all of these folders in advance. Let the exercises determine
what the workspace needs.

## Preparation before every new lab

Before assigning a lab, document its required tools and accounts, supported
OS/environment, official installation instructions, version or command checks
with expected results, and any project dependencies. Separate required setup
from optional editor conveniences. Do not assume a tool exists because it was
mentioned elsewhere. For cloud work, also include the resource, permission,
cost, authentication, and cleanup review before any action.

| First needed | Preparation to document and verify before the exercise |
| --- | --- |
| Phase 0 local scripts | VS Code, Python extension, uv, Python 3.13, Git; instructions above. |
| Phase 0 GitHub exercise | GitHub account, two-factor authentication, remote and authentication setup; no tokens in files or chat. |
| Phase 0 dependency management | Existing uv; inventory packages, introduce pyproject.toml and uv.lock, then verify locked synchronization. |
| Phase 0 local notebook | Microsoft Jupyter extension and ipykernel in the existing `.venv`; setup and kernel checks in the first notebook lab. |
| Phase 1 cloud setup | Browser, chosen Google identity, reviewed billing terms; install Google Cloud CLI only before its first command. Cloud Code is optional. |
| Phase 2 authentication | Working `gcloud`, explicit account/project choice and documented local ADC setup. |
| Phase 3 data labs | Browser/SQL interface and reviewed dataset access; Python libraries only if the chosen lab uses them. |
| Phase 4 preparation | Existing local Python environment; document any added dependencies and the test command. |
| Phase 5 ML | Per-lab uv project and scikit-learn, with the installation/checks specified in that phase. |
| Phase 6 containers | Docker or Podman and a working engine before building; deployment tools and cloud permissions checked separately. |
| Phase 7 managed ML | Chosen service's current access, pricing and eligibility; SDK only if required by the chosen lab. |
| Phase 8 infrastructure | Terraform CLI and version check before the first example. |
| Phase 9 automation | GitHub repository and chosen CI service; document identity and permissions before setup. |
| Phase 10 capstone | Recheck requirements for the selected project rather than installing every possible tool. |

The first local notebook is now part of Phase 0. Install only its Jupyter
extension and kernel requirements at that point. Installation of later tools
is not homework for Phase 0.

## VS Code and toolset

Current learner setup: Python, Pylance, Python Debugger, Jupyter, and GitHub
Pull Requests are installed. The notebook uses the project's `.venv` with
ipykernel declared in the dev dependency group. The PR extension is optional;
GitHub review can also be performed in the browser.

Install tools only when a phase requires them. The likely toolkit is:

- Visual Studio Code, Python extension, Jupyter extension, and Git support.
- GitHub for remote source control, issues, pull requests, and later GitHub
  Actions.
- GitHub Copilot Free for inline suggestions and short in-editor help, subject
  to its current feature and usage limits.
- Codex through its VS Code extension (or CLI later) for bounded
  multi-file tasks, explanations, and independent review, subject to current
  plan limits and availability.
- Google Cloud CLI (`gcloud`) and optionally the Cloud Code extension.
- Python virtual environments and project dependencies pinned per exercise.
- SQL in BigQuery; Docker/Podman only when containers are introduced.
- Terraform only when the infrastructure-as-code phase begins.

### Recommended setup for this course

Your current combination—VS Code, GitHub Copilot Free, and Codex with ChatGPT
Plus—is a sensible setup. Keep it for now; switching to another editor or
adding more AI subscriptions would create setup work without being necessary
for the learning goals. Codex offers an official VS Code extension, so both
assistants can be used in the editor.

Use them with distinct purposes rather than asking both to make the same
changes at once:

- **Copilot:** low-friction inline completion, small questions, and explaining
  the code currently open in VS Code.
- **Codex:** a clearly scoped implementation task, a focused test addition, or
  an independent review of a diff. The Codex extension can work in VS Code;
  its CLI is an optional later tool.
- **You:** decide the requirements, review changes, run checks, and make the
  final Git commit or merge decision.

Do not let two agents edit the same working tree concurrently. Use a branch or
Git worktree for isolated work if you later learn how to manage those safely.
For the detailed repeatable process, privacy advice, and prompt templates, see
[AI_WORKFLOW.md](AI_WORKFLOW.md).

Extensions improve the workflow, but do not replace learning the Console,
CLI, IAM, logs, Git, and resource lifecycle. Use official installation
instructions for your operating system and verify the publisher before
installing extensions.

## How to track progress

Use the [progress overview](#progress-overview) and the checkboxes within each
phase. Update the current phase and next task as you move forward. Mark only
what you have completed; a finished exercise does not automatically complete
all exit checks for its phase.

When the learner says a task is done, the assistant updates its checkbox and
the next-task pointer. Do not require a description of results. If the task
was only partly completed, leave its box unchecked and add a short progress
annotation if useful. Tie each proposed exercise to a specific plan item;
clearly label additional exercises as optional.

Personal learning notes are optional and are saved only when requested.
Reports or other artifacts explicitly required by a lab remain part of that
lab, including cloud cost and cleanup evidence. Checking a box never
authorizes cloud operations, a Git push, or a merge.

We can update this curriculum as your interests emerge. The sequence is
flexible: the goal is useful understanding, not completing every tutorial.

## Official reference shelf

These are the durable starting points. Recheck product pages, costs, and
eligibility at the time you use them.

- [Google Cloud documentation](https://cloud.google.com/docs)
- [Google Cloud getting started](https://cloud.google.com/docs/get-started)
- [Google Cloud Free Program](https://cloud.google.com/free)
- [Google Cloud pricing](https://cloud.google.com/pricing)
- [Google Skills training for Google Cloud](https://cloud.google.com/learn/training)
- [Google Cloud Architecture Center](https://cloud.google.com/architecture)
- [Google Cloud Well-Architected Framework](https://cloud.google.com/architecture/framework)
- [Google Cloud release notes](https://cloud.google.com/release-notes)
- [GitHub Copilot plans and usage](https://docs.github.com/en/copilot/get-started/plans)
- [GitHub repository best practices](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)
- [Responsible use of Copilot inline suggestions](https://docs.github.com/en/copilot/responsible-use/inline-suggestions)
- [Codex IDE extension](https://developers.openai.com/codex/ide/)
- [Using Codex with a ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
- [OpenAI data controls and model improvement](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance)

