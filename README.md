<div align="center">

<h1>Jacob Adm<br><sub><sub>AI Automation Engineer</sub></sub></h1>

<p><a href="https://www.linkedin.com/in/jacobadm"><img src="https://img.shields.io/badge/LinkedIn-0F6378?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>&nbsp;<a href="https://github.com/jacob-adm/homebrew-tap"><img src="https://img.shields.io/badge/Homebrew-jacob--adm%2Ftap-0F6378?style=flat-square&logo=homebrew&logoColor=white" alt="Homebrew tap"></a>&nbsp;<img src="https://img.shields.io/badge/tools-9-0F6378?style=flat-square" alt="9 tools">&nbsp;<img src="https://img.shields.io/badge/licence-Apache--2.0-0F6378?style=flat-square" alt="Apache-2.0 licence"></p>

Tools for QA, agent harnesses and DevOps toolchains.

<b><a href="#01-agent-harness">Agent harness</a>&emsp;<a href="#02-agentic-devops">Agentic DevOps</a>&emsp;<a href="#03-agent-tools">Agent tools</a>&emsp;<a href="#04-mobile">Mobile</a>&emsp;<a href="#05-research">Research</a>&emsp;<a href="#status-and-limits">Status and limits</a></b>

</div>

<br>

<!-- flow:begin -->
<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/rail.svg"><img src="assets/flow/rail.svg" alt="Where each tool runs: Agent starts (glassbox reach); Agent branches (git surface, git overlap); Pull request and CI (trust-path, release-drift, pr-merge-audit, suite-gate); Release (release-drift, devdrop); Afterwards (glassbox persist, bug-age)" width="100%"></picture><br>
<a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/glassbox-reach.svg"><img src="assets/flow/glassbox-reach.svg" alt="glassbox reach" width="20%"></picture></a><a href="https://github.com/jacob-adm/git-surface"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/git-surface.svg"><img src="assets/flow/git-surface.svg" alt="git surface" width="20%"></picture></a><a href="https://github.com/jacob-adm/trust-path"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/trust-path.svg"><img src="assets/flow/trust-path.svg" alt="trust-path" width="20%"></picture></a><a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/release-drift.svg"><img src="assets/flow/release-drift.svg" alt="release-drift" width="20%"></picture></a><a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/glassbox-persist.svg"><img src="assets/flow/glassbox-persist.svg" alt="glassbox persist" width="20%"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/git-overlap"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/git-overlap.svg"><img src="assets/flow/git-overlap.svg" alt="git overlap" width="20%"></picture></a><a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/release-drift.svg"><img src="assets/flow/release-drift.svg" alt="release-drift" width="20%"></picture></a><a href="https://github.com/jacob-adm/devdrop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/devdrop.svg"><img src="assets/flow/devdrop.svg" alt="devdrop" width="20%"></picture></a><a href="https://github.com/jacob-adm/bug-age"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/bug-age.svg"><img src="assets/flow/bug-age.svg" alt="bug-age" width="20%"></picture></a><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/pr-merge-audit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/pr-merge-audit.svg"><img src="assets/flow/pr-merge-audit.svg" alt="pr-merge-audit" width="20%"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><a href="https://github.com/jacob-adm/suite-gate"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/suite-gate.svg"><img src="assets/flow/suite-gate.svg" alt="suite-gate" width="20%"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/flow/blank.svg"><img src="assets/flow/blank.svg" alt="" width="20%"></picture>
</p>
<!-- flow:end -->

The command-line tools run unattended, in a CI job, a git hook or an agent harness. Each documents its exit statuses, so a non-zero exit fails a check or stops an agent. trust-path, release-drift, git-surface, git-overlap, glassbox and devdrop print JSON with `--json`, pr-merge-audit with `report --json`, and bug-age prints JSON by default. git-surface and git-overlap write tab-separated records by default, so they can feed each other in a pipeline. The six audit tools also print one shared result format with `--audit-json`, which [suite-gate](https://github.com/jacob-adm/suite-gate) reads.

<h2 id="01-agent-harness"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/g1.svg"><img src="assets/g1.svg" alt="01 Agent harness" width="100%"></picture></h2>

<p>
<a href="https://homenet-master-blueprint.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/homenet.svg"><img src="assets/homenet.svg" alt="homenet architecture blueprint" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/glassbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/glassbox.svg"><img src="assets/glassbox.svg" alt="glassbox" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/ai-automation-engineer-workstation"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/workstation.svg"><img src="assets/workstation.svg" alt="ai-automation-engineer-workstation" width="49%"></picture></a>
</p>

<details>
<summary><b>Wire it into an agent harness</b></summary>

Gate the start of an agent on what it could read.

```sh
glassbox reach --strict --json > reach.json && my-agent
```

The agent starts only when no sensitive location, such as SSH keys or cloud credentials, is readable.

Check what an agent session left behind in launch agents, startup files, git hooks, git config and agent configurations.

```sh
glassbox persist --repo . --save before.snapshot
my-agent
glassbox persist --repo . --since before.snapshot --strict
```

Before an agent's branch is pushed or merged, the same CI checks run locally. `echo HEAD | git surface main` reports what runs or is trusted, and `trust-path --ref HEAD` checks the workflows on that branch.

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

</details>

These stacks are shell pipelines. [suite-gate](https://github.com/jacob-adm/suite-gate) runs the branch and pull request checks as one command, a GitHub Action or an MCP server for agents, and gives one verdict per branch. The tested stacks, with their real output, are in [git-surface with other tools](https://github.com/jacob-adm/git-surface/blob/main/docs/other-tools.md) and [glassbox with other tools](https://github.com/jacob-adm/glassbox/blob/main/docs/integration.md).

</details>

<details>
<summary><b>Run the workstation</b></summary>

<br>

- Try it without changing your machine. `./tests/sandbox.sh` opens a throwaway Ubuntu 24.04 container.
- Use it every day on Ubuntu 22.04 or 24.04, on a PC, a VM, WSL2 or a cloud server.
- Use it on a headless cloud GPU server with `./install.sh --profile cloud`.

</details>

<h2 id="02-agentic-devops"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/g2.svg"><img src="assets/g2.svg" alt="02 Agentic DevOps" width="100%"></picture></h2>

<p>
<a href="https://github.com/jacob-adm/git-surface"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-surface.svg"><img src="assets/git-surface.svg" alt="git-surface" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/git-overlap"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/git-overlap.svg"><img src="assets/git-overlap.svg" alt="git-overlap" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/trust-path"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/trust-path.svg"><img src="assets/trust-path.svg" alt="trust-path" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/pr-merge-audit"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/pr-merge-audit.svg"><img src="assets/pr-merge-audit.svg" alt="pr-merge-audit" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/release-drift"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/release-drift.svg"><img src="assets/release-drift.svg" alt="release-drift" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/suite-gate"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/suite-gate.svg"><img src="assets/suite-gate.svg" alt="suite-gate" width="49%"></picture></a>
</p>

<details>
<summary><b>Wire them into CI</b> with what fails each check and the recipe</summary>

<br>

| Tool | The check fails when | Recipe |
|:--|:--|:--|
| [git-surface](https://github.com/jacob-adm/git-surface) | the pull request changes CI, hooks, agent instructions, install scripts, dependencies, executables or hidden content | [GitHub Actions and pre-push hook](https://github.com/jacob-adm/git-surface/blob/main/docs/ci.md), tested |
| [trust-path](https://github.com/jacob-adm/trust-path) | the pull request adds a path from untrusted input to a secret or credential. Paths already on the base branch do not fail it | [GitHub Actions](https://github.com/jacob-adm/trust-path/blob/main/docs/ci.md) |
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
| | Do all open pull requests merge and pass tests together? | [pr-merge-audit](https://github.com/jacob-adm/pr-merge-audit) | `pip install pr-merge-audit` | <a href="https://pypi.org/project/pr-merge-audit/"><img src="https://img.shields.io/pypi/v/pr-merge-audit?style=flat-square&color=0F6378&label=PyPI" alt="pr-merge-audit on PyPI"></a> |
| | What is the one verdict for this branch from all of these checks? | [suite-gate](https://github.com/jacob-adm/suite-gate) | `pip install suite-gate` | <a href="https://pypi.org/project/suite-gate/"><img src="https://img.shields.io/pypi/v/suite-gate?style=flat-square&color=0F6378&label=PyPI" alt="suite-gate on PyPI"></a> |
| Dependencies and releases | What changed between two releases, and what new code runs at install or startup? | [release-drift](https://github.com/jacob-adm/release-drift) | `pip install release-drift` | <a href="https://pypi.org/project/release-drift/"><img src="https://img.shields.io/pypi/v/release-drift?style=flat-square&color=0F6378&label=PyPI" alt="release-drift on PyPI"></a> |
| Afterwards (any project) | How long did fixed bugs live, in commits, days and releases? | [bug-age](https://github.com/jacob-adm/bug-age) | `pip install bug-age` | <a href="https://pypi.org/project/bug-age/"><img src="https://img.shields.io/pypi/v/bug-age?style=flat-square&color=0F6378&label=PyPI" alt="bug-age on PyPI"></a> |

</details>

<h2 id="03-agent-tools"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/g3.svg"><img src="assets/g3.svg" alt="03 Agent tools" width="100%"></picture></h2>

<p>
<a href="https://github.com/jacob-adm/air-sweep"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/air-sweep.svg"><img src="assets/air-sweep.svg" alt="air-sweep" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/origin-count"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/origin-count.svg"><img src="assets/origin-count.svg" alt="origin-count" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/rule-truth"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/rule-truth.svg"><img src="assets/rule-truth.svg" alt="rule-truth" width="49%"></picture></a>
</p>

air-sweep lists the aircraft near a latitude and longitude once and exits, as text, as one JSON object or as an MCP tool. It installs from GitHub with `pip install git+https://github.com/jacob-adm/air-sweep` and is not on PyPI.

An agent that researches a claim often finds one wire report republished on several sites and counts each copy as another confirmation. origin-count takes the text or HTML of the pages the agent has fetched and reports how many separate sources they come from, with the evidence for each match. It runs offline and returns none of the pages' wording, so an instruction hidden in a page cannot reach the agent through it. It installs from GitHub with `pip install git+https://github.com/jacob-adm/origin-count` and is not on PyPI.

An agent harness such as Claude Code decides before every shell command whether to run it, ask the user or refuse. The user steers that with allow, ask and deny rules in its settings file. Those rules match the text of a command, so they do less than they appear to. In 58 public settings files that deny a force push, a hard reset or `rm -rf`, every one let an ordinary variant of the denied command past the rule, and in 14 a variant ran with no prompt. rule-truth runs the same test on your own settings file and reports what Claude Code decides for each variant, inside its sandbox. It also keeps a record of the harness's decisions and scores any tool that predicts them. It installs from GitHub with `pip install git+https://github.com/jacob-adm/rule-truth` and is not on PyPI.

<h2 id="04-mobile"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/g4.svg"><img src="assets/g4.svg" alt="04 Mobile" width="100%"></picture></h2>

<p>
<a href="https://github.com/jacob-adm/devdrop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/devdrop.svg"><img src="assets/devdrop.svg" alt="devdrop" width="49%"></picture></a>
</p>

<details>
<summary><b>What devdrop is for</b></summary>

<br>

It checks each device before installing and skips any device the build cannot run on, with the reason, such as minimum SDK or iOS version, CPU architecture, simulator build versus device build, and provisioning profile. It is tested on emulators, simulators and a physical iPhone.

- Use it to try a release candidate on every device on the desk with one command.
- Use it to boot a set of emulators and simulators, install, launch and collect launch logs.
- Use it in CI. `--json` and `--junit FILE` report each device's result.

</details>

<h2 id="05-research"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/g5.svg"><img src="assets/g5.svg" alt="05 Research" width="100%"></picture></h2>

<p>
<a href="https://github.com/jacob-adm/bug-age"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/bug-age.svg"><img src="assets/bug-age.svg" alt="bug-age" width="49%"></picture></a>
<a href="https://gist.github.com/jacob-adm/5ca89ac799885954cc18e3dbc838a31c"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/concept-pair-grader.svg"><img src="assets/concept-pair-grader.svg" alt="concept-pair-grader" width="49%"></picture></a>
<a href="https://github.com/jacob-adm/ergonet-artifacts"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet.svg"><img src="assets/ergonet.svg" alt="ergonet demo" width="49%"></picture></a>
<a href="https://ergonet-tracker-showcase.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/ergonet-tracker.svg"><img src="assets/ergonet-tracker.svg" alt="ergonet-tracker showcase" width="49%"></picture></a>
<a href="https://promptpro.godaddysites.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/promptpro.svg"><img src="assets/promptpro.svg" alt="PromptPro" width="49%"></picture></a>
<a href="field-study.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/dark/studies.svg"><img src="assets/studies.svg" alt="Studies" width="49%"></picture></a>
</p>

<details>
<summary><b>All studies</b></summary>

<br>

When several agents work on one repository at once, branches pile up quickly, collide in the same files, and sometimes change code that runs or is trusted, such as workflows, hooks, install scripts and dependencies.

Tools for each of these problems already exist, but they are spread across many projects. These tools attempt to fill the gaps that remained, and most of them can be chained together.

Each tool was then checked against the tools already available, in a field study. glassbox came directly out of one, a study of the Sysinternals Suite. The method was documentation, real use, testing, licence compliance and attribution, with no reverse engineering. The [field study](field-study.md) gives the method and findings, and [related tools](related-tools.md) shows other projects alongside these, for comparison.

| Study | What it covers |
|:--|:--|
| [Field study](field-study.md) | Method and findings, with prior art for every tool and where the gaps were |
| [Replaying the 2026 attacks](replays.md) | Five real supply-chain attacks from 2026, seven releases in all, replayed against trust-path and release-drift, then release-drift against 121 attack samples it had not been tuned on, with what each tool reported, what it missed and what was fixed |
| [Related tools](related-tools.md) | Other projects alongside these, with what each covers and how they were tested |
| [Sysinternals Suite study](https://github.com/jacob-adm/glassbox/blob/main/docs/suite-study.md) | All 79 Suite tools, with licence position and which concepts carry over to macOS, Linux and agent tooling |
| [Feasibility and prior art](https://github.com/jacob-adm/glassbox/blob/main/docs/feasibility.md) | Each glassbox candidate checked against existing projects, with a decision to build, skip or adopt |
| [Merging and CI for agent workflows](https://github.com/jacob-adm/git-overlap/blob/main/docs/article.md) | Xuchen Yao's article mapped point by point to git-overlap and pr-merge-audit |
| [How long do bugs live?](https://github.com/jacob-adm/bug-age/blob/main/article/ARTICLE.md) | Bug lifespans in two Rust codebases, every figure checked against the data |
| [trust-path benchmark](https://github.com/jacob-adm/trust-path/blob/main/docs/benchmark.md) | Pinned public repositories, with zizmor's findings shown per workflow file |

</details>

## Status and limits

- **New.** All nine were first published in November 2026 and have been tested on demo and public repositories.
- **air-sweep** was first published in December 2026. Its positions come from adsb.lol, which allows 500 requests a day without a key, and it lists only the aircraft that receivers feeding that network hear.
- **origin-count** was first published in December 2026. It finds copies that share text or a label, and it does not detect a copy that was rewritten. Its one measurement on live pages covers a single day.
- **rule-truth** was first published in December 2026. Its record covers one harness version in its default permission mode, shell commands only, and 358 commands written by one author. A probe covers three kinds of deny rule and a fixed list of variants.
- **trust-path** covers ground that zizmor, poutine, octoscan and Gato-X also cover. Its benchmark shows where it and zizmor report the same findings and where they differ. Some of those differences may belong upstream rather than in a separate tool. Replayed against the TanStack worm of May 2026, it missed the attack until 0.6.0, which follows pull request code through the Actions cache.
- **release-drift** checks PyPI and npm releases. Replayed against six malicious package releases from 2026, version 0.1.2 reported five and 0.2.0 reports all six. See [Replaying the 2026 attacks](replays.md). On 119 attack samples from 2026 it had not been tuned on, it reported 114. On ordinary releases it stops about 1 in 10 single-version updates of popular packages, 1 in 5 to 1 in 3 for wheels, larger version jumps and less popular packages, and 2 in 5 for less popular PyPI packages. Most of those stops are changed build scripts, rebuilt binaries and new dependencies ([measurement](https://github.com/jacob-adm/release-drift/blob/main/docs/noise.md)).
- **git-overlap** reports textual conflicts only. Symbol-level overlap, a merge order and a live view are in Grove, not here.
- **bug-age** measures any Rust or Python project after the fact. Nothing in it is specific to AI agents.
- **glassbox** runs on macOS and Linux. It reports what a process can reach and does not enforce anything. Pair it with a sandbox for that.
- **suite-gate** adds no check of its own. It runs the other tools, so its verdict is only as good as theirs, and its gate covers git-surface, trust-path, release-drift and git-overlap.
- **devdrop** is tested on emulators, simulators and a physical iPhone, not yet on physical Android devices or iPads. It is not on PyPI.

<sub>Browse by topic
[supply-chain-security](https://github.com/search?q=user%3Ajacob-adm+topic%3Asupply-chain-security&type=repositories)&emsp;
[security-tools](https://github.com/search?q=user%3Ajacob-adm+topic%3Asecurity-tools&type=repositories)&emsp;
[git-tools](https://github.com/search?q=user%3Ajacob-adm+topic%3Agit-tools&type=repositories)&emsp;
[ai-agents](https://github.com/search?q=user%3Ajacob-adm+topic%3Aai-agents&type=repositories)&emsp;
[mobile](https://github.com/search?q=user%3Ajacob-adm+topic%3Amobile&type=repositories)</sub>

---

Jacob Adm is an AI Automation Engineer currently focusing on enterprise autonomous agent orchestration, deterministic runtime architectures, and high-assurance multi-agent systems. Follow for more deep dives on systems engineering with autonomous AI: [linkedin.com/in/jacobadm](https://www.linkedin.com/in/jacobadm)
