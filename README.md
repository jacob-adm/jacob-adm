<div align="center">

<h1>Jacob Adm<br><sub><sub>AI Automation Engineer</sub></sub></h1>

<p><a href="https://www.linkedin.com/in/jacobadm"><img src="https://img.shields.io/badge/LinkedIn-0F6378?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>&nbsp;<a href="https://huggingface.co/jadm11"><img src="https://img.shields.io/badge/Hugging%20Face-0F6378?style=flat-square&logo=huggingface&logoColor=white" alt="Hugging Face"></a>&nbsp;<a href="https://github.com/jacob-adm/homebrew-tap"><img src="https://img.shields.io/badge/Homebrew-jacob--adm%2Ftap-0F6378?style=flat-square&logo=homebrew&logoColor=white" alt="Homebrew tap"></a></p>

Tools for QA, agent harnesses and DevOps toolchains.

<b><a href="#agent-harness">Agent harness</a>&emsp;<a href="#agentic-devops">Agentic DevOps</a>&emsp;<a href="#agent-tools">Agent tools</a>&emsp;<a href="#mobile">Mobile</a>&emsp;<a href="#apps">Apps</a>&emsp;<a href="#research">Research</a>&emsp;<a href="#status-and-limits">Status and limits</a></b>

</div>

<br>

When several coding agents work on one repository, their branches collide and sometimes change code that runs or is trusted. These tools check what an agent can reach, what its branches change and what a release adds.

Short demos of the tools are in the [demo library](https://github.com/jacob-adm/demo-library), many with the full terminal session.

<!-- flow:begin -->
<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/rail.svg"><img src="assets/flow/rail.svg" alt="Where each tool runs: Agent starts (glassbox reach); Agent branches (git surface, git overlap); Pull request and CI (trust-path, release-drift, pr-merge-audit, suite-gate); Release (release-drift, devdrop); Afterwards (glassbox persist, bug-age)" width="100%"></picture><br>
<a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/glassbox-reach.svg"><img src="assets/flow/glassbox-reach.svg" alt="glassbox reach" width="20%"></picture></a><a href="https://github.com/jacob-adm/git-surface"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/git-surface.svg"><img src="assets/flow/git-surface.svg" alt="git surface" width="20%"></picture></a><a href="https://github.com/jacob-adm/trust-path"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/trust-path.svg"><img src="assets/flow/trust-path.svg" alt="trust-path" width="20%"></picture></a><a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/release-drift.svg"><img src="assets/flow/release-drift.svg" alt="release-drift" width="20%"></picture></a><a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/glassbox-persist.svg"><img src="assets/flow/glassbox-persist.svg" alt="glassbox persist" width="20%"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/git-overlap"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/git-overlap.svg"><img src="assets/flow/git-overlap.svg" alt="git overlap" width="20%"></picture></a><a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/release-drift.svg"><img src="assets/flow/release-drift.svg" alt="release-drift" width="20%"></picture></a><a href="https://github.com/jacob-adm/devdrop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/devdrop.svg"><img src="assets/flow/devdrop.svg" alt="devdrop" width="20%"></picture></a><a href="https://github.com/jacob-adm/bug-age"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/bug-age.svg"><img src="assets/flow/bug-age.svg" alt="bug-age" width="20%"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/pr-merge-audit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/pr-merge-audit.svg"><img src="assets/flow/pr-merge-audit.svg" alt="pr-merge-audit" width="20%"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/suite-gate"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/suite-gate.svg"><img src="assets/flow/suite-gate.svg" alt="suite-gate" width="20%"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture>
</p>
<!-- flow:end -->

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/section/01.svg"><img src="assets/section/01.svg" alt="" width="240"></picture></p>

## Agent harness

Harnesses and environments for running coding agents, and glassbox, which audits an agent before, during and after a session.

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/harness-2609"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/harness-2609.svg"><img src="assets/harness-2609.svg" alt="harness-2609. Coding agent harness built from the 18 recommendations of arXiv 2609.00006, each traced to a test, four with a stated deviation. Independent and unofficial." width="383"></picture></a><br><code>pipx install git+https://github.com/jacob-adm/harness-2609</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/harness-2609-chips.svg"><img src="assets/harness-2609-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/google-research/harness2/pull/37"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/harness2.svg"><img src="assets/harness2.svg" alt="harness2. Google Research framework that refines an agent's harness for each task. My pull request removes listed API keys and host tokens from agent subprocesses." width="383"></picture></a><br><code>google-research/harness2 pull request 37</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/harness2-chips.svg"><img src="assets/harness2-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<table><tr><td><a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/glassbox.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/glassbox.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/glassbox.svg"><img src="assets/glassbox.svg" alt="glassbox. Reports what an agent started from your terminal can read, what it leaves behind, and what it does while it runs. macOS and Linux."></picture></a><br><code>brew install jacob-adm/tap/glassbox</code><br><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/glassbox-chips.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/glassbox-chips.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/glassbox-chips.svg"><img src="assets/glassbox-chips.svg" alt=""></picture></td></tr></table>

<table align="left"><tr><td width="411"><a href="https://jacob-adm.github.io/homenet-blueprint/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/homenet.svg"><img src="assets/homenet.svg" alt="homenet. Architecture blueprint of homenet, an agent context harness for a human operator, with seven diagrams and two recorded demos. Not publicly available." width="383"></picture></a><br><code>jacob-adm.github.io/homenet-blueprint</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/homenet-chips.svg"><img src="assets/homenet-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/ai-automation-engineer-workstation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/workstation.svg"><img src="assets/workstation.svg" alt="workstation. Hardened, reproducible environment for running coding agents, with supply-chain quarantine, credential and worktree isolation, and a supervised task queue." width="383"></picture></a><br><code>github.com/jacob-adm/ai-automation-engineer-workstation</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/workstation-chips.svg"><img src="assets/workstation-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/section/02.svg"><img src="assets/section/02.svg" alt="" width="240"></picture></p>

## Agentic DevOps

Gates for repositories where coding agents write the branches, pull requests and dependency changes.

<table><tr><td><a href="https://github.com/jacob-adm/suite-gate"><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/suite-gate.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/suite-gate.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/suite-gate.svg"><img src="assets/suite-gate.svg" alt="suite-gate. Runs git-surface, trust-path, release-drift and git-overlap on a branch and gives one verdict from versioned rules. Command, GitHub Action or MCP server. The four tools become one check with one answer, and it keeps every finding that led to it. The rules come from the base branch, so a branch cannot loosen them for itself. The verdict is pass, warn, fail or error."></picture></a><br><code>pip install suite-gate</code><br><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/suite-gate-chips.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/suite-gate-chips.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/suite-gate-chips.svg"><img src="assets/suite-gate-chips.svg" alt=""></picture></td></tr></table>

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/git-surface"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-surface.svg"><img src="assets/git-surface.svg" alt="git-surface. Flags agent branches that change what runs or is trusted, such as CLAUDE.md, AGENTS.md, .mcp.json, hooks, workflows and lockfiles." width="383"></picture></a><br><code>pip install git-surface</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-surface-chips.svg"><img src="assets/git-surface-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/git-overlap"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-overlap.svg"><img src="assets/git-overlap.svg" alt="git-overlap. Shows which parallel agent branches will conflict before any merge, including uncommitted work in agent worktrees." width="383"></picture></a><br><code>pip install git-overlap</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-overlap-chips.svg"><img src="assets/git-overlap-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/trust-path"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/trust-path.svg"><img src="assets/trust-path.svg" alt="trust-path. Finds where issue or pull request text, or fork code, can reach a secret, a publishing token, a write permission or an AI agent action in GitHub Actions." width="383"></picture></a><br><code>pip install trust-path</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/trust-path-chips.svg"><img src="assets/trust-path-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/release-drift.svg"><img src="assets/release-drift.svg" alt="release-drift. Compares each package a lockfile change upgrades, so an agent's dependency bump shows the new code that runs at install or startup." width="383"></picture></a><br><code>pip install release-drift</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/release-drift-chips.svg"><img src="assets/release-drift-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<table><tr><td><a href="https://github.com/jacob-adm/pr-merge-audit"><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/pr-merge-audit.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/pr-merge-audit.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/pr-merge-audit.svg"><img src="assets/pr-merge-audit.svg" alt="pr-merge-audit. Merge-tests a batch of agent pull requests together and shows which combine, which conflict, which break tests and which were not tried."></picture></a><br><code>pip install pr-merge-audit</code><br><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/pr-merge-audit-chips.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/pr-merge-audit-chips.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/pr-merge-audit-chips.svg"><img src="assets/pr-merge-audit-chips.svg" alt=""></picture></td></tr></table>

<details>
<summary><b>Branch triage pipeline</b> with one list of agent branches through git-surface and git-overlap</summary>

<br>

```sh
git for-each-ref --format='%(refname:short)' refs/heads/agent/ > branches
git surface main < branches                        # which branches touch code that runs or is trusted
git footprint main < branches | git overlap | git pairmerge --onto main   # which pairs conflict
```

`git pairmerge` needs git 2.43 or later.

Before an agent's branch is pushed or merged, the same CI checks run locally. `echo HEAD | git surface main` reports what runs or is trusted, and `trust-path --ref HEAD` checks the workflows on that branch.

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
| During a task | Which aircraft are near this point right now? | [air-sweep](https://github.com/jacob-adm/air-sweep) | `pip install git+https://github.com/jacob-adm/air-sweep` | <a href="https://github.com/jacob-adm/air-sweep/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/air-sweep?style=flat-square&color=0F6378&label=release" alt="air-sweep latest release"></a> |
| | How many separate sources are behind these news pages? | [origin-count](https://github.com/jacob-adm/origin-count) | `pip install git+https://github.com/jacob-adm/origin-count` | <a href="https://github.com/jacob-adm/origin-count/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/origin-count?style=flat-square&color=0F6378&label=release" alt="origin-count latest release"></a> |
| | Can this Mac make a short video clip from a prompt or an image? Run `local-take setup` after installing. | [local-take](https://github.com/jacob-adm/local-take) | `pip install git+https://github.com/jacob-adm/local-take` | <a href="https://github.com/jacob-adm/local-take/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/local-take?style=flat-square&color=0F6378&label=release" alt="local-take latest release"></a> |
| | Which fine-tuning run scores better on my task, beyond the noise? Does the chat template in a GGUF change the score? Install with `[mlx]` or `[torch]` to train. The template check needs llama.cpp's `llama-server`. | [tune-verdict](https://github.com/jacob-adm/tune-verdict) | `pip install git+https://github.com/jacob-adm/tune-verdict` | <a href="https://github.com/jacob-adm/tune-verdict/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/tune-verdict?style=flat-square&color=0F6378&label=release" alt="tune-verdict latest release"></a> |
| | Is this failed Databricks run safe to repair, which runs already wrote twice, and is this bundle deployment still what was approved? Needs the Databricks CLI, signed in. | [lakehouse-receipts](https://github.com/jacob-adm/lakehouse-receipts) | `pip install git+https://github.com/jacob-adm/lakehouse-receipts` | <a href="https://github.com/jacob-adm/lakehouse-receipts/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/lakehouse-receipts?style=flat-square&color=0F6378&label=release" alt="lakehouse-receipts latest release"></a> |
| | Can only one coding agent take this Azure DevOps card, and was its pull request checked and merged before the card closed? Needs an access token. | [ado-board-agent](https://github.com/jacob-adm/ado-board-agent) | `pip install git+https://github.com/jacob-adm/ado-board-agent` | <a href="https://github.com/jacob-adm/ado-board-agent/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/ado-board-agent?style=flat-square&color=0F6378&label=release" alt="ado-board-agent latest release"></a> |
| Branches pile up | Which branches change workflows, hooks, install scripts, lockfiles or hidden content? | [git-surface](https://github.com/jacob-adm/git-surface) | `pip install git-surface` | <a href="https://pypi.org/project/git-surface/"><img src="https://img.shields.io/pypi/v/git-surface?style=flat-square&color=0F6378&label=PyPI" alt="git-surface on PyPI"></a> |
| | Which branches will conflict with each other, including uncommitted work in worktrees? | [git-overlap](https://github.com/jacob-adm/git-overlap) | `pip install git-overlap` | <a href="https://pypi.org/project/git-overlap/"><img src="https://img.shields.io/pypi/v/git-overlap?style=flat-square&color=0F6378&label=PyPI" alt="git-overlap on PyPI"></a> |
| Before merge | Can PR titles, issue bodies or fork code reach a secret or publishing token in GitHub Actions? | [trust-path](https://github.com/jacob-adm/trust-path) | `pip install trust-path` | <a href="https://pypi.org/project/trust-path/"><img src="https://img.shields.io/pypi/v/trust-path?style=flat-square&color=0F6378&label=PyPI" alt="trust-path on PyPI"></a> |
| | Which open pull requests merge and pass tests together? | [pr-merge-audit](https://github.com/jacob-adm/pr-merge-audit) | `pip install pr-merge-audit` | <a href="https://pypi.org/project/pr-merge-audit/"><img src="https://img.shields.io/pypi/v/pr-merge-audit?style=flat-square&color=0F6378&label=PyPI" alt="pr-merge-audit on PyPI"></a> |
| | What is the one verdict for this branch from git-surface, trust-path, release-drift and git-overlap? | [suite-gate](https://github.com/jacob-adm/suite-gate) | `pip install suite-gate` | <a href="https://pypi.org/project/suite-gate/"><img src="https://img.shields.io/pypi/v/suite-gate?style=flat-square&color=0F6378&label=PyPI" alt="suite-gate on PyPI"></a> |
| Dependencies and releases | What changed between two releases, and what new code runs at install or startup? | [release-drift](https://github.com/jacob-adm/release-drift) | `pip install release-drift` | <a href="https://pypi.org/project/release-drift/"><img src="https://img.shields.io/pypi/v/release-drift?style=flat-square&color=0F6378&label=PyPI" alt="release-drift on PyPI"></a> |
| | Which attached devices can run this build, and did it install on each? | [devdrop](https://github.com/jacob-adm/devdrop) | `pip install git+https://github.com/jacob-adm/devdrop` | <a href="https://github.com/jacob-adm/devdrop/releases/latest"><img src="https://img.shields.io/github/v/release/jacob-adm/devdrop?style=flat-square&color=0F6378&label=release" alt="devdrop latest release"></a> |
| Afterwards (Rust and Python) | How long did fixed bugs live, in commits, days and releases? | [bug-age](https://github.com/jacob-adm/bug-age) | `pip install bug-age` | <a href="https://pypi.org/project/bug-age/"><img src="https://img.shields.io/pypi/v/bug-age?style=flat-square&color=0F6378&label=PyPI" alt="bug-age on PyPI"></a> |

</details>

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/section/03.svg"><img src="assets/section/03.svg" alt="" width="240"></picture></p>

## Agent tools

Commands and MCP tools an agent can call.

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/air-sweep"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/air-sweep.svg"><img src="assets/air-sweep.svg" alt="air-sweep. Lists the aircraft near a point right now, nearest first, as a command, one JSON object or an MCP tool an agent can call." width="383"></picture></a><br><code>pip install git+https://github.com/jacob-adm/air-sweep</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/air-sweep-chips.svg"><img src="assets/air-sweep-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/origin-count"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/origin-count.svg"><img src="assets/origin-count.svg" alt="origin-count. Tells an agent how many separate sources are behind a set of news pages. Republished copies of one report count once." width="383"></picture></a><br><code>pip install git+https://github.com/jacob-adm/origin-count</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/origin-count-chips.svg"><img src="assets/origin-count-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/local-take"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/local-take.svg"><img src="assets/local-take.svg" alt="local-take. Makes short video clips with sound from a prompt or a still image, using a model that runs on your Mac." width="383"></picture></a><br><code>pip install git+https://github.com/jacob-adm/local-take</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/local-take-chips.svg"><img src="assets/local-take-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/tune-verdict"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/tune-verdict.svg"><img src="assets/tune-verdict.svg" alt="tune-verdict. Fine-tunes small models on a Mac or Linux and says which run scores better beyond the noise, and whether a GGUF's chat template changes the score." width="383"></picture></a><br><code>pip install git+https://github.com/jacob-adm/tune-verdict</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/tune-verdict-chips.svg"><img src="assets/tune-verdict-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/lakehouse-receipts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/lakehouse-receipts.svg"><img src="assets/lakehouse-receipts.svg" alt="lakehouse-receipts. Says whether a failed Databricks run is safe to repair, finds runs that wrote rows twice, runs tests there and deploys only what was approved." width="383"></picture></a><br><code>pip install git+https://github.com/jacob-adm/lakehouse-receipts</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/lakehouse-receipts-chips.svg"><img src="assets/lakehouse-receipts-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/ado-board-agent"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ado-board-agent.svg"><img src="assets/ado-board-agent.svg" alt="ado-board-agent. Runs any coding agent from Azure DevOps Boards cards. One agent takes a card, and the tool closes it only after the pull request is merged." width="383"></picture></a><br><code>pip install git+https://github.com/jacob-adm/ado-board-agent</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ado-board-agent-chips.svg"><img src="assets/ado-board-agent-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/bug-age"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/bug-age.svg"><img src="assets/bug-age.svg" alt="bug-age. Measures how long fixed bugs lived, in commits, days and releases, from git history alone. Rust and Python projects, with an MCP server that reads its reports." width="383"></picture></a><br><code>pip install bug-age</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/bug-age-chips.svg"><img src="assets/bug-age-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/prompt-cicd-example"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/prompt-cicd-example.svg"><img src="assets/prompt-cicd-example.svg" alt="prompt-cicd-example. Working example of CI/CD for prompts and chat templates. A pull request shows the exact text each model receives, and a merge updates a live page." width="383"></picture></a><br><code>github.com/jacob-adm/prompt-cicd-example</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/prompt-cicd-example-chips.svg"><img src="assets/prompt-cicd-example-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

A [LoRA adapter for Gemma 3 270M](https://huggingface.co/jadm11/gemma-3-270m-it-date-rewriting-lora-mlx) and its [dataset](https://huggingface.co/datasets/jadm11/date-rewriting), with 1,400 recorded answers from six tune-verdict runs and the untuned model, are on Hugging Face.

The comparison in tune-verdict also [runs in the browser](https://huggingface.co/spaces/jadm11/tune-verdict), with nothing to install. The scores stay on the page.

The chat template examples in prompt-cicd-example [run in the browser](https://huggingface.co/spaces/jadm11/chat-template-examples) too. They show the text a model receives and do not run a model.

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/section/04.svg"><img src="assets/section/04.svg" alt="" width="240"></picture></p>

## Mobile

Builds onto every device on the desk at once.

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/devdrop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/devdrop.svg"><img src="assets/devdrop.svg" alt="devdrop. Installs one Android or iOS build on every attached phone, tablet, emulator and simulator, and skips any device the build cannot run on, with the reason." width="383"></picture></a><br><code>pip install git+https://github.com/jacob-adm/devdrop</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/devdrop-chips.svg"><img src="assets/devdrop-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/devdrop-agent-testers"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/devdrop-agent-testers.svg"><img src="assets/devdrop-agent-testers.svg" alt="devdrop-agent-testers. devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published." width="383"></picture></a><br><code>github.com/jacob-adm/devdrop-agent-testers</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/devdrop-agent-testers-chips.svg"><img src="assets/devdrop-agent-testers-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/section/05.svg"><img src="assets/section/05.svg" alt="" width="240"></picture></p>

## Apps

A prompt manager, a skin for iTerm2 and a web app for learning rhythms.

<table><tr><td><a href="https://github.com/jacob-adm/promptpro"><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/promptpro.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/promptpro.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/promptpro.svg"><img src="assets/promptpro.svg" alt="PromptPro. Desktop prompt manager for macOS and Linux, with clipboard capture and a browser extension that shares the same local library. One shortcut puts a saved prompt into the app or web page you are using. There is no account, and the desktop app opens no network connection. The desktop app, browser extension, command line and MCP server share one local library."></picture></a><br><code>github.com/jacob-adm/promptpro</code><br><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/promptpro-chips.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/promptpro-chips.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/promptpro-chips.svg"><img src="assets/promptpro-chips.svg" alt=""></picture></td></tr></table>

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/raised-panes"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/raised-panes.svg"><img src="assets/raised-panes.svg" alt="raised-panes. Skin for iTerm2 on macOS that turns every pane into its own raised card. Light, dark, or the two alternating like an Othello board." width="383"></picture></a><br><code>pipx install git+https://github.com/jacob-adm/raised-panes</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/raised-panes-chips.svg"><img src="assets/raised-panes-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/rhythm-wheel"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/rhythm-wheel.svg"><img src="assets/rhythm-wheel.svg" alt="rhythm-wheel. Web app that shows a rhythm as a circle. Turn the rings until eleven dance rhythms fall into place, hear them and see the steps." width="383"></picture></a><br><code>jacob-adm.github.io/rhythm-wheel</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/rhythm-wheel-chips.svg"><img src="assets/rhythm-wheel-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/section/06.svg"><img src="assets/section/06.svg" alt="" width="240"></picture></p>

## Research

Measurement, experiments and the studies behind the tools.

<table><tr><td><a href="https://gist.github.com/jacob-adm/5ca89ac799885954cc18e3dbc838a31c"><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/concept-pair-grader.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/concept-pair-grader.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/concept-pair-grader.svg"><img src="assets/concept-pair-grader.svg" alt="concept-pair-grader. Notebook that measures whether independent judges agree with the 38 grades of an interdisciplinary assessment. Only AI models have judged so far."></picture></a><br><code>concept_pair_grader.ipynb</code><br><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/concept-pair-grader-chips.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/concept-pair-grader-chips.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/concept-pair-grader-chips.svg"><img src="assets/concept-pair-grader-chips.svg" alt=""></picture></td></tr></table>

<table align="left"><tr><td width="411"><a href="https://github.com/jacob-adm/ergonet-artifacts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet.svg"><img src="assets/ergonet.svg" alt="ergonet. Recorded demo of Ergonet, a multi-agent development system. The three deliverables shown were prepared in advance. Not publicly available." width="383"></picture></a><br><code>jacob-adm.github.io/ergonet-artifacts</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet-chips.svg"><img src="assets/ergonet-chips.svg" alt="" width="383"></picture></td></tr></table>
<picture><img align="left" src="assets/flow/gap.svg" alt="" width="0" height="1"></picture>
<table align="left"><tr><td width="411"><a href="https://ergonet-tracker-showcase.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet-tracker.svg"><img src="assets/ergonet-tracker.svg" alt="ergonet-tracker. Project tracker that compiles Gherkin stories into the context an agent needs, standalone or linked to Ergonet. Not publicly available." width="383"></picture></a><br><code>ergonet-tracker-showcase.netlify.app</code><br><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet-tracker-chips.svg"><img src="assets/ergonet-tracker-chips.svg" alt="" width="383"></picture></td></tr></table>
<br clear="all">

<table><tr><td><a href="field-study.md"><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/studies.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/studies.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/studies.svg"><img src="assets/studies.svg" alt="studies. Field study, attack replays, benchmarks and related tools, with the method and evidence behind each tool and what it missed."></picture></a><br><code>field-study.md and replays.md</code><br><picture><source media="(prefers-color-scheme: dark) and (min-width: 1280px)" srcset="assets/dark/wide/studies-chips.svg"><source media="(min-width: 1280px) and (prefers-color-scheme: light)" srcset="assets/wide/studies-chips.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/dark/studies-chips.svg"><img src="assets/studies-chips.svg" alt=""></picture></td></tr></table>

<details>
<summary><b>All studies</b></summary>

<br>

When several agents work on one repository at once, branches pile up quickly, collide in the same files, and sometimes change code that runs or is trusted, such as workflows, hooks, install scripts and dependencies.

Tools for each of these problems already exist, but they are spread across many projects. These tools attempt to fill the gaps that remained, and most of them can be chained together.

Each of these tools was then checked against the tools already available, in a field study. harness-2609, workstation, PromptPro, raised-panes, rhythm-wheel, local-take, tune-verdict, lakehouse-receipts, ado-board-agent and prompt-cicd-example were not part of it. glassbox came directly out of one, a study of the Sysinternals Suite. The method was documentation, testing, licence compliance and attribution. An early pass that read the Suite binaries was deleted, and nothing in the study depends on it. The [field study](field-study.md) gives the method and findings, and [related tools](related-tools.md) shows other projects alongside these, for comparison.

| Study | What it covers |
|:--|:--|
| [Field study](field-study.md) | Method and findings, with where prior art was found and the gaps that remained |
| [Tools I did not build](not-built.md) | Ideas that were dropped, with the measurement or the existing tool that decided each one |
| [Replaying the 2026 attacks](replays.md) | Five real supply-chain attacks from 2026, covering six package releases and one repository's workflows, replayed against trust-path and release-drift, then release-drift against 121 attack samples it had not been tuned on and trust-path against 16 more workflow attack paths, with what each tool reported, what it missed and what was fixed |
| [Workflows before the attack](https://huggingface.co/datasets/jadm11/workflows-before-attack) | A dataset of the workflow files of 20 projects as they were just before someone attacked them, with the documented way in for each, for testing a security scanner. Four projects' files are linked instead of copied. It gives trust-path's first result on all 21 attacks, misses included |
| [Related tools](related-tools.md) | Other projects alongside these, with what each covers and how most of them were tested |
| [Sysinternals Suite study](https://github.com/jacob-adm/glassbox/blob/main/docs/suite-study.md) | All 79 Suite tools, with licence position and which concepts carry over to macOS, Linux and agent tooling |
| [Feasibility and prior art](https://github.com/jacob-adm/glassbox/blob/main/docs/feasibility.md) | Each glassbox candidate checked against existing projects, with a decision to build, skip or adopt |
| [Merging and CI for agent workflows](https://github.com/jacob-adm/git-overlap/blob/main/docs/article.md) | Xuchen Yao's article mapped point by point to git-overlap and pr-merge-audit |
| [How long do bugs live?](https://github.com/jacob-adm/bug-age/blob/main/article/ARTICLE.md) | Bug lifespans in two Rust codebases, every figure checked against the data |
| [Bug lifetimes](https://huggingface.co/datasets/jadm11/bug-lifetimes) | A dataset of 700 bug fixes from requests, flask, tokenizers and rust-sdk, 479 of them with an estimate of how long the bug was in the code, measured with bug-age |
| [trust-path benchmark](https://github.com/jacob-adm/trust-path/blob/main/docs/benchmark.md) | Pinned public repositories and agent workflows, with the workflow files where trust-path and zizmor report injection |
| [devdrop and an AI tester](https://github.com/jacob-adm/devdrop-agent-testers/blob/main/docs/results.md) | devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published, including the ones that did not work |
| [A Graffiti Future Story](https://jacob-adm.github.io/a-graffiti-future-story/) | A metadata study of my 74 Facebook cover photos from 2012 to 2025, with the date, motifs, palette and style of each, and the 200 links between them in my comments drawn as a network |

</details>

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/section/plain.svg"><img src="assets/section/plain.svg" alt="" width="240"></picture></p>

## Status and limits

- **New.** Most of these tools were first published in November and December 2026.
- **They report, they do not enforce.** glassbox is not a sandbox, and suite-gate's verdict is only as good as the tools it runs.
- **They miss things.** trust-path missed the TanStack worm of May 2026 until 0.6.0. release-drift reported 114 of the 119 attack samples it could compare, and it also stops between 1 in 10 and 1 in 7 ordinary single-version updates of popular packages.
- **harness2** is a Google Research project, not one of mine. I contributed one fix.

[Status and limits of each project](status.md) lists what each one was tested on and what it does not do.

<sub>Browse by topic
[supply-chain-security](https://github.com/search?q=user%3Ajacob-adm+topic%3Asupply-chain-security&type=repositories)&emsp;
[security-tools](https://github.com/search?q=user%3Ajacob-adm+topic%3Asecurity-tools&type=repositories)&emsp;
[git-tools](https://github.com/search?q=user%3Ajacob-adm+topic%3Agit-tools&type=repositories)&emsp;
[ai-agents](https://github.com/search?q=user%3Ajacob-adm+topic%3Aai-agents&type=repositories)&emsp;
[mobile](https://github.com/search?q=user%3Ajacob-adm+topic%3Amobile&type=repositories)</sub>

---

Jacob Adm is an AI Automation Engineer currently focusing on autonomous agent orchestration, deterministic runtime architectures, and high-assurance multi-agent systems. Follow for more deep dives on systems engineering with autonomous AI: [linkedin.com/in/jacobadm](https://www.linkedin.com/in/jacobadm)
