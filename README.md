<div align="center">

<h1>Jacob Adm<br><sub><sub>AI Automation Engineer</sub></sub></h1>

<p><a href="https://www.linkedin.com/in/jacobadm"><img src="https://img.shields.io/badge/LinkedIn-0F6378?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>&nbsp;<a href="https://github.com/jacob-adm/homebrew-tap"><img src="https://img.shields.io/badge/Homebrew-jacob--adm%2Ftap-0F6378?style=flat-square&logo=homebrew&logoColor=white" alt="Homebrew tap"></a></p>

Tools for QA, agent harnesses and DevOps toolchains.

<b><a href="#01-agent-harness">Agent harness</a>&emsp;<a href="#02-agentic-devops">Agentic DevOps</a>&emsp;<a href="#03-agent-tools">Agent tools</a>&emsp;<a href="#04-mobile">Mobile</a>&emsp;<a href="#05-apps">Apps</a>&emsp;<a href="#06-research">Research</a>&emsp;<a href="#status-and-limits">Status and limits</a></b>

</div>

<br>

When several coding agents work on one repository, their branches collide and sometimes change code that runs or is trusted. These tools check what an agent can reach, what its branches change and what a release adds.

<!-- flow:begin -->
<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/rail.svg"><img src="assets/flow/rail.svg" alt="Where each tool runs: Agent starts (glassbox reach); Agent branches (git surface, git overlap); Pull request and CI (trust-path, release-drift, pr-merge-audit, suite-gate); Release (release-drift, devdrop); Afterwards (glassbox persist, bug-age)" width="100%"></picture><br>
<a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/glassbox-reach.svg"><img src="assets/flow/glassbox-reach.svg" alt="glassbox reach" width="20%"></picture></a><a href="https://github.com/jacob-adm/git-surface"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/git-surface.svg"><img src="assets/flow/git-surface.svg" alt="git surface" width="20%"></picture></a><a href="https://github.com/jacob-adm/trust-path"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/trust-path.svg"><img src="assets/flow/trust-path.svg" alt="trust-path" width="20%"></picture></a><a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/release-drift.svg"><img src="assets/flow/release-drift.svg" alt="release-drift" width="20%"></picture></a><a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/glassbox-persist.svg"><img src="assets/flow/glassbox-persist.svg" alt="glassbox persist" width="20%"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/git-overlap"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/git-overlap.svg"><img src="assets/flow/git-overlap.svg" alt="git overlap" width="20%"></picture></a><a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/release-drift.svg"><img src="assets/flow/release-drift.svg" alt="release-drift" width="20%"></picture></a><a href="https://github.com/jacob-adm/devdrop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/devdrop.svg"><img src="assets/flow/devdrop.svg" alt="devdrop" width="20%"></picture></a><a href="https://github.com/jacob-adm/bug-age"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/bug-age.svg"><img src="assets/flow/bug-age.svg" alt="bug-age" width="20%"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/pr-merge-audit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/pr-merge-audit.svg"><img src="assets/flow/pr-merge-audit.svg" alt="pr-merge-audit" width="20%"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/suite-gate"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/suite-gate.svg"><img src="assets/flow/suite-gate.svg" alt="suite-gate" width="20%"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture>
</p>
<!-- flow:end -->

## 01 Agent harness

Harnesses and environments for running coding agents, and glassbox, which audits an agent before, during and after a session.

<p>
<a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/glassbox.svg"><img src="assets/glassbox.svg" alt="glassbox. Reports what an agent started from your terminal can read, what it leaves behind, and what it does while it runs. macOS and Linux." width="410"></picture></a>
<a href="https://homenet-master-blueprint.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/homenet.svg"><img src="assets/homenet.svg" alt="homenet. Architecture blueprint of homenet, an agent context harness for a human operator, with seven diagrams and two recorded demos. Not publicly available." width="410"></picture></a>
<a href="https://github.com/jacob-adm/ai-automation-engineer-workstation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/workstation.svg"><img src="assets/workstation.svg" alt="workstation. Hardened, reproducible environment for running coding agents, with supply-chain quarantine, credential and worktree isolation, and a supervised task queue." width="410"></picture></a>
<a href="https://github.com/jacob-adm/harness-2609"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/harness-2609.svg"><img src="assets/harness-2609.svg" alt="harness-2609. Coding agent harness built from the 18 recommendations of arXiv 2609.00006, each traced to a test, four with a stated deviation. Independent and unofficial." width="410"></picture></a>
<a href="https://github.com/google-research/harness2/pull/37"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/harness2.svg"><img src="assets/harness2.svg" alt="harness2. Google Research framework that refines an agent's harness for each task. My pull request removes listed API keys and host tokens from agent subprocesses." width="410"></picture></a>
</p>

<details>
<summary><b>Wire it into an agent harness</b></summary>

Gate the start of an agent on what it could read and where it could plant something that runs later.

```sh
glassbox reach --strict --json > reach.json && my-agent
```

The agent starts only when no sensitive location, such as SSH keys or cloud credentials, is readable and no persistence point, such as a shell startup file, can be written or created. Run it inside the agent's sandbox, because an ordinary home directory has writable startup files.

Check what an agent session left behind in launch agents, startup files, git hooks, git config and agent configurations.

```sh
glassbox persist --repo . --save before.snapshot
my-agent
glassbox persist --repo . --since before.snapshot --strict
```

Before an agent's branch is pushed or merged, the same CI checks run locally. `echo HEAD | git surface main` reports what runs or is trusted, and `trust-path --ref HEAD` checks the workflows on that branch.

</details>

<details>
<summary><b>Run the workstation</b></summary>

<br>

Clone it first with `git clone https://github.com/jacob-adm/ai-automation-engineer-workstation`, then run the commands from that directory.

- Try it without changing your machine. `./tests/sandbox.sh` opens a throwaway Ubuntu 24.04 container.
- Use it every day on Ubuntu 22.04 or 24.04, on a PC, a VM, WSL2 or a cloud server.
- Use it on a headless cloud GPU server with `./install.sh --profile cloud`.
- Use it on a Mac with `./install.sh --profile minimal`, which installs no packages, builds the workstation program with Rust and links the config files.

</details>

## 02 Agentic DevOps

Gates for repositories where coding agents write the branches, pull requests and dependency changes.

<p>
<a href="https://github.com/jacob-adm/git-surface"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-surface.svg"><img src="assets/git-surface.svg" alt="git-surface. Flags agent branches that change what runs or is trusted, such as CLAUDE.md, AGENTS.md, .mcp.json, hooks, workflows and lockfiles." width="410"></picture></a>
<a href="https://github.com/jacob-adm/git-overlap"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-overlap.svg"><img src="assets/git-overlap.svg" alt="git-overlap. Shows which parallel agent branches will conflict before any merge, including uncommitted work in agent worktrees." width="410"></picture></a>
<a href="https://github.com/jacob-adm/trust-path"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/trust-path.svg"><img src="assets/trust-path.svg" alt="trust-path. Finds where issue or pull request text, or fork code, can reach a secret, a publishing token, a write permission or an AI agent action in GitHub Actions." width="410"></picture></a>
<a href="https://github.com/jacob-adm/pr-merge-audit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/pr-merge-audit.svg"><img src="assets/pr-merge-audit.svg" alt="pr-merge-audit. Merge-tests a batch of agent pull requests together and shows which combine, which conflict, which break tests and which were not tried." width="410"></picture></a>
<a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/release-drift.svg"><img src="assets/release-drift.svg" alt="release-drift. Compares each package a lockfile change upgrades, so an agent's dependency bump shows the new code that runs at install or startup." width="410"></picture></a>
<a href="https://github.com/jacob-adm/suite-gate"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/suite-gate.svg"><img src="assets/suite-gate.svg" alt="suite-gate. Runs git-surface, trust-path, release-drift and git-overlap on a branch and gives one verdict from versioned rules. Command, GitHub Action or MCP server." width="410"></picture></a>
</p>

<details>
<summary><b>Branch triage pipeline</b> with one list of agent branches through git-surface and git-overlap</summary>

<br>

```sh
git for-each-ref --format='%(refname:short)' refs/heads/agent/ > branches
git surface main < branches                        # which branches touch code that runs or is trusted
git footprint main < branches | git overlap | git pairmerge --onto main   # which pairs conflict
```

`git pairmerge` needs git 2.43 or later.

Follow up on what git-surface reports.

- For a `ci` record, run `trust-path --ref <branch>` to check whether the changed workflow exposes a secret to untrusted text.
- For a `deps` record, download both versions of the dependency into two existing directories with `release-drift fetch pypi NAME VERSION DIR` (or `npm`), then compare them with `release-drift diff OLD NEW`.
- git-overlap predicts conflicts from the files each branch changes. pr-merge-audit then confirms them by merging the pull requests and running the tests.

These stacks are shell pipelines. [suite-gate](https://github.com/jacob-adm/suite-gate) runs git-surface, trust-path, release-drift and git-overlap as one command, a GitHub Action or an MCP server for agents, and gives one verdict per branch. The tested stacks, with their real output, are in [git-surface with other tools](https://github.com/jacob-adm/git-surface/blob/main/docs/other-tools.md) and [glassbox with other tools](https://github.com/jacob-adm/glassbox/blob/main/docs/integration.md).

</details>

<details>
<summary><b>Wire them into CI</b> with what fails each check and the recipe</summary>

<br>

The command-line tools run unattended, in a CI job, a git hook or an agent harness. Each documents its exit statuses, so a non-zero exit fails a check or stops an agent. trust-path, release-drift, git-surface, git-overlap, glassbox and devdrop print JSON with `--json`, pr-merge-audit with `report --json`, and bug-age writes its results as JSON. git-surface and git-overlap write tab-separated records by default, and git surface also reads the records that git footprint writes. git-surface, git-overlap, trust-path, release-drift, pr-merge-audit and glassbox also print one shared result format with `--audit-json`, which [suite-gate](https://github.com/jacob-adm/suite-gate) reads.

| Tool | The check fails when | Recipe |
|:--|:--|:--|
| [git-surface](https://github.com/jacob-adm/git-surface) | the pull request changes CI, hooks, agent instructions, submodules or CODEOWNERS, install scripts, dependencies, executables or hidden content | [GitHub Actions and pre-push hook](https://github.com/jacob-adm/git-surface/blob/main/docs/ci.md), tested |
| [trust-path](https://github.com/jacob-adm/trust-path) | the pull request adds a path from untrusted input to a secret or credential. Paths already on the base branch do not fail it | [GitHub Actions](https://github.com/jacob-adm/trust-path/blob/main/docs/ci.md), tested |
| [release-drift](https://github.com/jacob-adm/release-drift) | a lockfile change upgrades a package with a finding, or a package cannot be compared | [GitHub Actions and pre-commit hook](https://github.com/jacob-adm/release-drift/blob/main/docs/ci.md) |
| [git-overlap](https://github.com/jacob-adm/git-overlap) | two branches share a path or do not merge cleanly | [Recipes](https://github.com/jacob-adm/git-overlap/blob/main/docs/recipes.md) |
| [pr-merge-audit](https://github.com/jacob-adm/pr-merge-audit) | a script reads `result` and `merged` in `report --json` and finds a pull request that does not merge or pass tests | [Commands](https://github.com/jacob-adm/pr-merge-audit/blob/main/docs/commands.md) |
| [suite-gate](https://github.com/jacob-adm/suite-gate) | a finding has a severity its rules fail on, or a check could not run | [GitHub Action](https://github.com/jacob-adm/suite-gate/blob/main/docs/action.md), tested |
| [devdrop](https://github.com/jacob-adm/devdrop) | any selected device is not `ok`. `--junit FILE` gives one testcase per device | [Reports for CI](https://github.com/jacob-adm/devdrop/blob/main/docs/ci.md) |

</details>

<details>
<summary><b>Versions and install</b></summary>

<br>

| Stage | Question | Tool | Install | Version |
|:--|:--|:--|:--|:--|
| Before an agent runs | What can this process read, write and reach on this machine? | [glassbox](https://github.com/jacob-adm/glassbox) | `brew install jacob-adm/tap/glassbox` | <a href="https://github.com/jacob-adm/glassbox/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/glassbox?style=flat-square&color=0F6378&label=release" alt="glassbox latest release"></a> |
| Branches pile up | Which branches change workflows, hooks, install scripts, lockfiles or hidden content? | [git-surface](https://github.com/jacob-adm/git-surface) | `pip install git-surface` | <a href="https://pypi.org/project/git-surface/"><img src="https://img.shields.io/pypi/v/git-surface?style=flat-square&color=0F6378&label=PyPI" alt="git-surface on PyPI"></a> |
| | Which branches will conflict with each other, including uncommitted work in worktrees? | [git-overlap](https://github.com/jacob-adm/git-overlap) | `pip install git-overlap` | <a href="https://pypi.org/project/git-overlap/"><img src="https://img.shields.io/pypi/v/git-overlap?style=flat-square&color=0F6378&label=PyPI" alt="git-overlap on PyPI"></a> |
| Before merge | Can PR titles, issue bodies or fork code reach a secret or publishing token in GitHub Actions? | [trust-path](https://github.com/jacob-adm/trust-path) | `pip install trust-path` | <a href="https://pypi.org/project/trust-path/"><img src="https://img.shields.io/pypi/v/trust-path?style=flat-square&color=0F6378&label=PyPI" alt="trust-path on PyPI"></a> |
| | Which open pull requests merge and pass tests together? | [pr-merge-audit](https://github.com/jacob-adm/pr-merge-audit) | `pip install pr-merge-audit` | <a href="https://pypi.org/project/pr-merge-audit/"><img src="https://img.shields.io/pypi/v/pr-merge-audit?style=flat-square&color=0F6378&label=PyPI" alt="pr-merge-audit on PyPI"></a> |
| | What is the one verdict for this branch from git-surface, trust-path, release-drift and git-overlap? | [suite-gate](https://github.com/jacob-adm/suite-gate) | `pip install suite-gate` | <a href="https://pypi.org/project/suite-gate/"><img src="https://img.shields.io/pypi/v/suite-gate?style=flat-square&color=0F6378&label=PyPI" alt="suite-gate on PyPI"></a> |
| Dependencies and releases | What changed between two releases, and what new code runs at install or startup? | [release-drift](https://github.com/jacob-adm/release-drift) | `pip install release-drift` | <a href="https://pypi.org/project/release-drift/"><img src="https://img.shields.io/pypi/v/release-drift?style=flat-square&color=0F6378&label=PyPI" alt="release-drift on PyPI"></a> |
| | Which attached devices can run this build, and did it install on each? | [devdrop](https://github.com/jacob-adm/devdrop) | `pip install git+https://github.com/jacob-adm/devdrop` | <a href="https://github.com/jacob-adm/devdrop/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/devdrop?style=flat-square&color=0F6378&label=release" alt="devdrop latest release"></a> |
| Afterwards (Rust and Python) | How long did fixed bugs live, in commits, days and releases? | [bug-age](https://github.com/jacob-adm/bug-age) | `pip install bug-age` | <a href="https://pypi.org/project/bug-age/"><img src="https://img.shields.io/pypi/v/bug-age?style=flat-square&color=0F6378&label=PyPI" alt="bug-age on PyPI"></a> |

</details>

## 03 Agent tools

Commands and MCP tools an agent calls during a task.

<p>
<a href="https://github.com/jacob-adm/air-sweep"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/air-sweep.svg"><img src="assets/air-sweep.svg" alt="air-sweep. Lists the aircraft near a point right now, nearest first, as a command, one JSON object or an MCP tool an agent can call." width="410"></picture></a>
<a href="https://github.com/jacob-adm/origin-count"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/origin-count.svg"><img src="assets/origin-count.svg" alt="origin-count. Tells an agent how many separate sources are behind a set of news pages. Republished copies of one report count once." width="410"></picture></a>
<a href="https://github.com/jacob-adm/local-take"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/local-take.svg"><img src="assets/local-take.svg" alt="local-take. Makes short video clips with sound from a prompt or a still image, using a model that runs on your Mac." width="410"></picture></a>
</p>

air-sweep lists the aircraft near a latitude and longitude once and exits, as text, as one JSON object or as an MCP tool. It installs from GitHub with `pip install git+https://github.com/jacob-adm/air-sweep` and is not on PyPI.

An agent that researches a claim often finds one wire report republished on several sites and counts each copy as another confirmation. origin-count takes the text or HTML of the pages the agent has fetched and reports how many separate sources they come from, with the evidence for each match. It runs offline and returns none of the pages' wording, so an instruction hidden in a page cannot reach the agent through it. It installs from GitHub with `pip install git+https://github.com/jacob-adm/origin-count` and is not on PyPI.

local-take makes a short video clip with sound from a description or a still image. The model is LTX-2.5 by Lightricks, downloaded once and run on the Mac itself, so there is no charge for each clip. A clip does not start when memory or disk is short, and a running clip is stopped before the disk is full. It installs from GitHub with `pip install git+https://github.com/jacob-adm/local-take` and is not on PyPI.

## 04 Mobile

Builds onto every device on the desk at once.

<p>
<a href="https://github.com/jacob-adm/devdrop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/devdrop.svg"><img src="assets/devdrop.svg" alt="devdrop. Installs one Android or iOS build on every attached phone, tablet, emulator and simulator, and skips any device the build cannot run on, with the reason." width="410"></picture></a>
<a href="https://github.com/jacob-adm/devdrop-agent-testers"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/devdrop-agent-testers.svg"><img src="assets/devdrop-agent-testers.svg" alt="devdrop-agent-testers. devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published." width="410"></picture></a>
</p>

<details>
<summary><b>What devdrop is for</b></summary>

<br>

It checks each device before installing and skips any device the build cannot run on, with the reason, such as minimum SDK or iOS version, CPU architecture, simulator build versus device build, and provisioning profile. It is tested on emulators, simulators and a physical iPhone.

- Use it to try a release candidate on every device on the desk with one command.
- Use it to boot a set of emulators and simulators, install, launch and collect launch logs.
- Use it in CI. `--json` and `--junit FILE` report each device's result.
- Use it with an AI tester. In the [devdrop-agent-testers](https://github.com/jacob-adm/devdrop-agent-testers) study, devdrop's JSON became the bug report that mobile-agent-testers reproduced.

</details>

## 05 Apps

A desktop app for everyday work and a web app for learning rhythms.

<p>
<a href="https://github.com/jacob-adm/promptpro"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/promptpro.svg"><img src="assets/promptpro.svg" alt="PromptPro. Desktop prompt manager for macOS and Linux, with clipboard capture and a browser extension that shares the same local library." width="410"></picture></a>
<a href="https://github.com/jacob-adm/rhythm-wheel"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/rhythm-wheel.svg"><img src="assets/rhythm-wheel.svg" alt="rhythm-wheel. Web app that shows a rhythm as a circle. Turn the rings until eleven dance rhythms fall into place, hear them and see the steps." width="410"></picture></a>
</p>

## 06 Research

Measurement, experiments and the studies behind the tools.

<p>
<a href="https://github.com/jacob-adm/bug-age"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/bug-age.svg"><img src="assets/bug-age.svg" alt="bug-age. Measures how long fixed bugs lived, in commits, days and releases, from git history alone. Rust and Python projects." width="410"></picture></a>
<a href="https://gist.github.com/jacob-adm/5ca89ac799885954cc18e3dbc838a31c"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/concept-pair-grader.svg"><img src="assets/concept-pair-grader.svg" alt="concept-pair-grader. Notebook that measures whether independent judges agree with the 38 grades of an interdisciplinary assessment. Only AI models have judged so far." width="410"></picture></a>
<a href="https://github.com/jacob-adm/ergonet-artifacts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet.svg"><img src="assets/ergonet.svg" alt="ergonet. Recorded demo of Ergonet, a multi-agent development system. The three deliverables shown were prepared in advance. Not publicly available." width="410"></picture></a>
<a href="https://ergonet-tracker-showcase.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet-tracker.svg"><img src="assets/ergonet-tracker.svg" alt="ergonet-tracker. Project tracker that compiles Gherkin stories into the context an agent needs, standalone or linked to Ergonet. Not publicly available." width="410"></picture></a>
<a href="field-study.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/studies.svg"><img src="assets/studies.svg" alt="studies. Field study, attack replays, benchmarks and related tools, with the method and evidence behind each tool and what it missed." width="410"></picture></a>
</p>

<details>
<summary><b>All studies</b></summary>

<br>

When several agents work on one repository at once, branches pile up quickly, collide in the same files, and sometimes change code that runs or is trusted, such as workflows, hooks, install scripts and dependencies.

Tools for each of these problems already exist, but they are spread across many projects. These tools attempt to fill the gaps that remained, and most of them can be chained together.

Each of these tools was then checked against the tools already available, in a field study. harness-2609, workstation, PromptPro, rhythm-wheel and local-take were not part of it. glassbox came directly out of one, a study of the Sysinternals Suite. The method was documentation, testing, licence compliance and attribution. An early pass that read the Suite binaries was deleted, and nothing in the study depends on it. The [field study](field-study.md) gives the method and findings, and [related tools](related-tools.md) shows other projects alongside these, for comparison.

| Study | What it covers |
|:--|:--|
| [Field study](field-study.md) | Method and findings, with where prior art was found and the gaps that remained |
| [Tools I did not build](not-built.md) | Ideas that were dropped, with the measurement or the existing tool that decided each one |
| [Replaying the 2026 attacks](replays.md) | Five real supply-chain attacks from 2026, covering six package releases and one repository's workflows, replayed against trust-path and release-drift, then release-drift against 121 attack samples it had not been tuned on and trust-path against 16 more workflow attack paths, with what each tool reported, what it missed and what was fixed |
| [Related tools](related-tools.md) | Other projects alongside these, with what each covers and how most of them were tested |
| [Sysinternals Suite study](https://github.com/jacob-adm/glassbox/blob/main/docs/suite-study.md) | All 79 Suite tools, with licence position and which concepts carry over to macOS, Linux and agent tooling |
| [Feasibility and prior art](https://github.com/jacob-adm/glassbox/blob/main/docs/feasibility.md) | Each glassbox candidate checked against existing projects, with a decision to build, skip or adopt |
| [Merging and CI for agent workflows](https://github.com/jacob-adm/git-overlap/blob/main/docs/article.md) | Xuchen Yao's article mapped point by point to git-overlap and pr-merge-audit |
| [How long do bugs live?](https://github.com/jacob-adm/bug-age/blob/main/article/ARTICLE.md) | Bug lifespans in two Rust codebases, every figure checked against the data |
| [trust-path benchmark](https://github.com/jacob-adm/trust-path/blob/main/docs/benchmark.md) | Pinned public repositories and agent workflows, with the workflow files where trust-path and zizmor report injection |
| [devdrop and an AI tester](https://github.com/jacob-adm/devdrop-agent-testers/blob/main/docs/results.md) | devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published, including the ones that did not work |

</details>

## Status and limits

- **New.** The nine tools under Versions and install were first published in November 2026 and have been tested on demo and public repositories, and devdrop also on devices.
- **harness-2609** was first published in December 2026. It has been run on small tasks only, and nothing yet measures how well it solves real ones. AI agents have tested its safety controls and no person has. It runs on macOS only and is not on PyPI.
- **harness2** is a Google Research project, not one of mine. I contributed the fix on the card, merged in November 2026. It removes a fixed list of variables from the environment and is not a sandbox.
- **air-sweep** was first published in December 2026. Its positions come from adsb.lol, which allows 500 requests a day without a key, and it lists only the aircraft that receivers feeding that network hear.
- **origin-count** was first published in December 2026. It finds copies that share text or a label, and it does not detect a copy that was rewritten. Its one measurement on live pages covers a single day.
- **local-take** was first published in December 2026. It has been run on one Mac, an M4 Pro with 48 GB. It needs Apple silicon and about 53 GB of free disk to install, and the model has its own licence. The model does not follow every part of a prompt, and the [examples](https://github.com/jacob-adm/local-take/blob/main/docs/examples.md) list what it got wrong.
- **trust-path** covers ground that zizmor, poutine, octoscan and Gato-X also cover. Its benchmark shows where it and zizmor report the same findings and where they differ. Some of those differences may belong upstream rather than in a separate tool. Replayed against the TanStack worm of May 2026, it missed the attack until 0.6.0, which follows pull request code through the Actions cache. Of 16 more workflow attack paths from 2026, it reported 11 when first run, 2 in part, and missed 3 that 0.11.0 now reports. See [Replaying the 2026 attacks](replays.md).
- **release-drift** checks PyPI and npm releases. Replayed against six malicious package releases from 2026, version 0.1.2 reported five and 0.2.0 reports all six. The sixth, axios, was re-checked on a reconstruction because the sample had been deleted. See [Replaying the 2026 attacks](replays.md). Of 121 attack samples from 2026 it had not been tuned on, 119 could be compared and 114 were reported. On ordinary releases, comparing the code alone, it stops about 1 in 10 single-version updates of popular packages, 1 in 5 to 1 in 3 for wheels, larger version jumps and less popular packages, and 2 in 5 for less popular PyPI packages. Most of those stops are changed build scripts, rebuilt binaries and new dependencies. The lockfile check also compares how each release was published, which raises the first figure to about 1 in 7 ([measurement](https://github.com/jacob-adm/release-drift/blob/main/docs/noise.md)).
- **git-overlap** reports textual conflicts only. Symbol-level overlap, a merge order and a live view are in Grove, not here.
- **bug-age** measures any Rust or Python project after the fact. Nothing in it is specific to AI agents.
- **glassbox** runs on macOS and Linux. It reports what a process can reach and enforces no access rule. `glassbox watch --pause` can stop an agent process when a trigger fires, and a sandbox is still what enforces limits.
- **suite-gate** adds no check of its own. It runs the other tools, so its verdict is only as good as theirs, and its gate covers git-surface, trust-path, release-drift and git-overlap.
- **pr-merge-audit** builds and tests the open pull requests it tries, so it is too slow to run as a check on each branch. By default it does not try drafts or pull requests that change no test files, and its report lists each one with the reason. Its report repeats only if the project's own tests do.
- **PromptPro** runs on Apple silicon Macs and x86_64 Linux. The macOS files are signed with a Developer ID certificate and notarized by Apple. The Linux files are not signed and have been run only in containers.
- **rhythm-wheel** shows simplified beginner steps, and its sounds only suggest the real instruments. Its [sources](https://github.com/jacob-adm/rhythm-wheel/blob/main/SOURCES.md) list which details have no direct source.
- **workstation** installs packages on Ubuntu 22.04 and 24.04. On a Mac it installs no packages, builds the workstation program with Rust and links the config files.
- **devdrop** is tested on emulators, simulators and a physical iPhone, not yet on physical Android devices or iPads. It is not on PyPI.

<sub>Browse by topic
[supply-chain-security](https://github.com/search?q=user%3Ajacob-adm+topic%3Asupply-chain-security&type=repositories)&emsp;
[security-tools](https://github.com/search?q=user%3Ajacob-adm+topic%3Asecurity-tools&type=repositories)&emsp;
[git-tools](https://github.com/search?q=user%3Ajacob-adm+topic%3Agit-tools&type=repositories)&emsp;
[ai-agents](https://github.com/search?q=user%3Ajacob-adm+topic%3Aai-agents&type=repositories)&emsp;
[mobile](https://github.com/search?q=user%3Ajacob-adm+topic%3Amobile&type=repositories)</sub>

---

Jacob Adm is an AI Automation Engineer currently focusing on autonomous agent orchestration, deterministic runtime architectures, and high-assurance multi-agent systems. Follow for more deep dives on systems engineering with autonomous AI: [linkedin.com/in/jacobadm](https://www.linkedin.com/in/jacobadm)
