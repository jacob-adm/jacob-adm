# Replaying the 2026 supply-chain attacks

The suite was tested against five real supply-chain attacks from 2026, covering six package releases and one repository's workflows, and then against 121 attack samples it had not been tuned on, to see whether each tool
raises a warning on the actual attack and not only on examples written for its tests. Sixteen more
workflow attack paths from 2026 were replayed in December. This page
lists what was run, what each tool reported, what it missed, and what was changed as a result.

## Method

Replaying an attack means showing a tool what the attack left behind. Nothing was installed,
built or run.

- **The TanStack worm.** The attack entered through TanStack/router's GitHub Actions workflows.
  trust-path read those workflow files from the repository's public git history at `b1c061a`, the
  last commit on `main` before the attack. That commit holds no attack code.
- **The six malicious package releases.** PyPI and npm removed these releases. Copies came from
  [DataDog's malicious software packages dataset](https://github.com/DataDog/malicious-software-packages-dataset),
  a public research dataset that stores each package in a password-protected zip. release-drift
  compared each one with the clean release before it, taken from PyPI or npm.
- **Isolation.** The zips were opened only inside a container with no network, a read-only file
  system, no Linux capabilities and an unprivileged user, with the samples mounted read-only and
  unpacked into memory that cannot execute files. The samples were deleted after the run. Only
  their SHA-256 hashes and the tools' output were kept.

## Results

| Attack | Source | Tool | Before | After |
| --- | --- | --- | --- | --- |
| TanStack worm (May) | [postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) | trust-path | No record | `cache` path from `bundle-size.yml` to `release.yml`, which holds `id-token: write` (0.6.0) |
| LiteLLM 1.82.7 | [GHSA-5mg7-485q-xm76](https://github.com/advisories/GHSA-5mg7-485q-xm76) | release-drift | `blob added` in `litellm/proxy/proxy_server.py` | Same |
| LiteLLM 1.82.8 | [GHSA-5mg7-485q-xm76](https://github.com/advisories/GHSA-5mg7-485q-xm76) | release-drift | `pth added litellm_init.pth` | Same |
| tensorlake 0.5.144 | [GHSA-8g63-53c9-65j2](https://github.com/tensorlakeai/tensorlake/security/advisories/GHSA-8g63-53c9-65j2) | release-drift | `blob added` (14) and `url-host added` (3) in `lib/Math_Symbol.js`; `npm-script added preinstall=node lib/setup.mjs` (see the note below) | Same |
| Cline 2.3.0 | [GHSA-9ppg-jx86-fqw7](https://github.com/cline/cline/security/advisories/GHSA-9ppg-jx86-fqw7) | release-drift | `npm-script added postinstall=npm install -g openclaw@latest` | Same |
| plain-crypto-js 4.2.1 | [axios postmortem](https://github.com/axios/axios/issues/10636) | release-drift | `npm-script added postinstall=node setup.js` | Same |
| axios 1.14.1 | [axios postmortem](https://github.com/axios/axios/issues/10636) | release-drift | No record | `dependency added dependencies plain-crypto-js` (0.2.0) |

"Before" is trust-path 0.5.0 and release-drift 0.1.2, the versions the replays ran on. "After" is
the first release with the fix.

## What was missed, and what changed

- **The TanStack worm.** The attacker's code ran in a `pull_request_target` job with read-only
  permissions and no secrets, so trust-path found no path in that job. The credential was reached
  through the GitHub Actions cache: the job's shared setup action saved a cache that the release
  workflow restored. trust-path 0.6.0 follows a job that runs pull request code through the cache
  to the default-branch jobs that use the same cache step
  ([The Actions cache](https://github.com/jacob-adm/trust-path/blob/main/docs/model.md#the-actions-cache)).
  Since GitHub made the Actions cache read-only for untrusted runs (26 June 2026), trust-path
  0.12.0 reports this path only where the workflow lets an untrusted run write the cache. The
  TanStack/router workflow at `b1c061a` predates that change, so reproduce its path with
  `--cache-mode-default write`, the mode that matches May.
- **axios 1.14.1.** The release changed only `package.json`, to add the dependency
  `plain-crypto-js`, whose install script carried the payload. release-drift 0.2.0 reports the
  dependencies a release adds.
- **An unpacked directory one level too high.** The first run passed each npm sample as the
  directory above `package/`. That is not the documented form, and release-drift silently
  compared it one level too high and missed the install scripts. Repacked as `.tgz`, both were
  reported. release-drift 0.2.0 reads that directory from inside `package/`.

## Workflow attacks replayed since

TanStack was the first workflow attack replayed. Sixteen more paths from 2026, in 15 repositories,
followed on 7 and 22 December 2026. For each one, trust-path read the workflow files at the last
commit on the default branch before the attack. The list and the path each source describes were
written down before trust-path ran, and a path counts as reported only when a record names the same
workflow, the same kind of path and a credential the source names. No attack code was fetched.

| Attacks | Paths | Reported | In part | Missed | Measured with |
| --- | --- | --- | --- | --- | --- |
| February to July: hackerbot-claw (7 repositories), Cline (2 paths), elementary-data, asyncapi/generator | 11 | 7 | 1 | 3 | 0.10.1 |
| 18 to 20 December, fork pull requests: gemini-cli, genesis-world, cybersemics/em, ophis, gcp-metrics-action | 5 | 4 | 1 | 0 | 0.11.0 |

- **February to July.** The three misses were a branch name and a list of file names that passed
  through a step output, and an AI agent that could write the cache that publish jobs restore. The
  partial result was an injection that was not linked to a token stored by the checkout step.
  trust-path 0.11.0 was changed to report all four, so its result on them is not an independent test.
- **December.** trust-path was not changed for these. For gemini-cli it reports the job and the API
  key that the attack reached, but names the upstream run's artifact as the way in, not the checkout
  of the fork's code.
- **Not every attack succeeded.** Two of the December workflows did not start, one ran a script that
  stopped on a syntax error, and an agent in the February campaign refused the injected
  instructions. The path was in the workflow file in each case.

Each repository, commit, source and result is in trust-path's
[benchmark](https://github.com/jacob-adm/trust-path/blob/main/docs/benchmark.md#incidents), with the
attacks that could not be replayed and the reason.

## Held-out test

> **Re-checked.** A later test found that the dataset stores some files as a directory of the same
> name holding the file. The same 121 samples (identical hashes) were run again with that handled:
> none of them used that layout, and every result below was the same.

The fixes above were shaped by the six replayed packages, so release-drift was then tested on
attacks it had not seen. The sample was fixed before any download: every sample from 2026 in the
dataset's hijacked-package category (`compromised_lib`), minus the five above that are in it, left
21 PyPI samples and 522 npm samples. All 21 PyPI samples and 100 npm samples chosen with a fixed random seed were
taken, 121 in all. Each was compared with the highest earlier release not itself in the dataset, or
with an empty package when there was none (10 cases). The run used release-drift's main branch as
of 23 November 2026, in the same sealed container, and the samples were deleted afterwards.

| | Compared | Reported | Missed |
| --- | --- | --- | --- |
| npm | 100 | 100 | 0 |
| PyPI | 19 | 14 | 5 |
| All | 119 | 114 (95.8%) | 5 |

Two PyPI samples (xinference 2.6.1 and 2.6.2) hold module files without package metadata and could
not be compared.

- **Misses.** All five are PyPI wheels: durabletask 1.4.1, 1.4.2 and 1.4.3, guardrails-ai 0.10.1
  and mistralai 2.4.6. In each, the only changed Python files are package `__init__.py` modules,
  and the added lines import `subprocess` and `urllib.request`. The payload is ordinary Python that
  runs when the package is imported, with no install script, startup file or encoded blob, and
  release-drift does not classify ordinary module code. These misses were not fixed one by one.
- **The npm result counts campaigns more than once.** 23 samples are one campaign, packages that
  each added the dependency `easy-day-js`, and the install scripts found across all 100 are 10
  distinct commands. Six samples were reported only for new dependencies on common libraries,
  which may not be the attack itself.

## Checks that keep passing

- trust-path's benchmark runs TanStack/router at `b1c061a` and the 15 repositories above
  ([benchmark](https://github.com/jacob-adm/trust-path/blob/main/docs/benchmark.md)).
- release-drift's `tests/test_replays.py` rebuilds each package attack from harmless stand-ins
  with the same shape and asserts the record above.

## Limits

- **A record is a warning, not a verdict.** The same kinds of record also appear for ordinary
  releases. How often is measured in release-drift's
  [Findings on ordinary releases](https://github.com/jacob-adm/release-drift/blob/main/docs/noise.md).
- **axios after the fix** was checked against the clean 1.14.0 `package.json` with the added
  dependency, the change the attack made, not against the deleted sample.
- **tensorlake.** The advisory says the payload ran through a `preinstall` hook, and the sample
  has one: its `package.json` holds `"preinstall": "node lib/setup.mjs"`. The first replay passed
  release-drift the dataset's folder for the sample, which holds the package one level down
  (`package/`) beside a `package_info` file, so the package's own `package.json` was not read as
  the root. That run reported the 14 blobs, the 3 hosts in `lib/Math_Symbol.js` and a fourth host,
  `slsa.dev`, from the `package_info` file, and no install script. Given the `package/` folder or a
  tarball of it, release-drift 0.1.2 and 0.6.0 also report
  `npm-script added package.json preinstall=node lib/setup.mjs`. Re-checked on 26 November 2026 in
  the same sealed container. The six `tensorlake-native-*` 0.5.144 packages that the advisory also
  names are still on npm; none of their `package.json` files has a script, and each holds only
  `package.json` and the native library.
- **Not replayed.** axios 0.30.4, the second malicious axios release, is not in the dataset.
