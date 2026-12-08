# Tools we did not build

Most tool ideas should stop before any code is written. This page lists ideas that were measured and
dropped, with the number that decided each one. It covers work from 26 November to 8 December 2026.

## Method

Each idea had to pass three checks, in this order:

1. **Does the problem happen in real use?** Measured on public repositories or on recorded agent sessions.
2. **Does a fix already exist?** If it does, use it or contribute to it.
3. **Can someone act on the output?** If not, a report has no value.

Where the table gives a bar, it was set before the measurement. Not every earlier tool went through
these checks first. Some were built and then set aside when an existing tool turned out to cover the
job, which is why the checks now come before the code.

## Measured on public data

| Question | Result | Bar to continue | Decision |
|:--|:--|:--|:--|
| Do test suites reach services or files outside their repository? | 2 of 20 suites | 4 of 20 | Stopped |
| Do pull requests written by agents loosen infrastructure access? | 6 of 174 pull requests (3.4%) | 5% | Stopped |
| Do active repositories hard-code AI models that have been retired? | 4 of 33 repositories (12%) | 2% | The problem is real. [model-sunset](https://github.com/acus9345/model-sunset) found 10 of 10 cases, so no new tool |
| Do workflows read a shortened `gh` list as if it were complete? | 2 of 177 commands (1%) | 10% | Stopped |
| Has a changed MCP tool description been used in a real attack? | No confirmed case found | 1 case | Stopped |

- **Test suites.** 10 Python and 10 TypeScript repositories with an `AGENTS.md` or `CLAUDE.md`, run in
  containers with the network removed. 37 were tried, and 17 could not be counted because the install
  failed or fewer than 10 tests passed. Projects that need a database or other services are
  under-represented. One of the two cases was a deliberate use of a public test service.
- **Infrastructure access.** Terraform, Kubernetes, Helm and Ansible changes from the
  [AIDev](https://huggingface.co/datasets/hao-li/AIDev) dataset, matched by pattern. Four of the six were
  Ansible `become`, which is routine. Pattern matching gives a lower bound.
- **Retired models.** Repositories came from code search, which is not a random sample. The scanner was
  run on the four repositories with a retired model.
- **`gh` lists.** 375 workflow files from code search, not a random sample. 177 commands had no limit
  and could be replayed. Filters built from variables were not measured.
- **MCP descriptions.** A search on 26 November 2026. Research demonstrations exist.

## Measured on recorded agent sessions

These numbers come from one developer's sessions. They show what happened there, not how common it is
elsewhere.

| Question | Result | Bar to continue | Decision |
|:--|:--|:--|:--|
| Does compacting a long conversation lose the user's instructions? | 1 of 103 short instructions missing after 73 compactions | Losses that matter later | Stopped |
| Does a pipe hide a failed check from the agent's shell? | 696 of 701 runs with visible failure text returned success. At most 16 had a commit, push or ticket step later in the same command | No number set | The shell setting `pipefail` covers it |
| Do agents repeat slow checks with nothing changed? | 36 of 1,073 runs, 0.6 of 29.8 hours (2%) | 10% of the time | Stopped |
| Do push hooks rerun a suite that just passed? | 58 of 355 slow pushes (16%) | 25% | Stopped |

## Tested with a prototype or a small setup

| Question | Result | Bar to continue | Decision |
|:--|:--|:--|:--|
| Does a symbol search tool help a small local model find the callers of a function? | 3 of 9 right with the tool, 1 of 9 and 0 of 9 in two runs without it (gpt-oss:20b) | 6 of 9 | Prototype dropped |
| Do agents in parallel worktrees need a tool to isolate their services? | Containers, networks and volumes were already separate. Only a fixed host port collided | No existing fix | Docker Compose covers it |

- **Symbol search.** Nine questions about callers per run. The run that got 1 of 9 without the tool had
  model errors on four questions. With the tool available, the model used it for two of the nine.

## Existing tools found first

These ideas stopped at the search for an existing fix. The projects were found by search and read from
their descriptions. They were not run.

| Idea | Existing projects |
|:--|:--|
| Remove each change in a branch and see whether a test notices | [sin-caso-rojo](https://github.com/isazajuancarlos/sin-caso-rojo) |
| Replay a repository's past bugs to its AI reviewer | [reviewreplay](https://github.com/GgauravJ05/reviewreplay) |
| Check AI-written bug reports against the code they describe | [SlopGuard](https://github.com/foudreeeee/SlopGuard), [SlopProof](https://github.com/premanand8800/slopproof), [slopgate](https://github.com/vaibhav4046/slopgate) |

## Related documents

- [Field study](field-study.md), for the tools that were built
- [Feasibility and prior art](https://github.com/jacob-adm/glassbox/blob/main/docs/feasibility.md), for the glassbox candidates that were skipped
