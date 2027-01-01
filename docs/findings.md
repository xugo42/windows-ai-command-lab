# Six phases with DeepSeek Flash

[简体中文](findings.zh-CN.md) · [Home](../README.md) · [Methods](methods.md) · [Tables](../data/README.md)

We started with a shell question. In practice, we needed to observe whether a process started, what arrived at the next program, and whether the final output met the brief.

## 1. The same string can be a path or an API route

Three Bash scripts each received two input sets. The direct-argument task required file statistics, six received arguments and a Git digest. Under default Git Bash conversion, all six runs exited normally with correct file statistics and digest, yet a route had become a file path. Excluding only the route prefix preserved the route and allowed real paths to be translated. Disabling conversion everywhere broke a real path in a separate mixed-input check.

| Direct task | All checks passed | Normal exit with wrong result |
|---|---:|---:|
| Git Bash, default | 0/6 | 6/6 |
| Git Bash, selective exclusion | 6/6 | 0/6 |
| niubash 1.5.10 | 6/6 | 0/6 |
| fauxnix 2.3.0 with Windows PowerShell 5.1 | 0/6 | 0/6 |
| fauxnix 2.3.0 with PowerShell 7.7 | 0/6 | 0/6 |

The fauxnix translations stopped before completing the complex script. In a separate task that allowed other implementations, niubash passed 2/6. PowerShell 7 and Python each passed 6/6 there. [Included replay counts](../data/01-replay.json) cover 72 of 102 replays. Differences in task and script matter. These compatibility checks cannot rank all shells.

## 2. A fixed launcher can make work harder

In a restricted workspace, a guide that steered agents toward a particular Python launcher produced more incidents. A subsequent batch changed both the inputs and the guide, including how to choose the executable.

| Within-batch comparison | Runs | Unexpected errors | Retries |
|---|---:|---:|---:|
| Main, usual | 15 | 13 | 13 |
| Main, original guide | 15 | 29 | 28 |
| Follow-up, usual | 6 | 8 | 7 |
| Follow-up, revised guide | 6 | 1 | 2 |

All 42 submissions passed. Of 51 unexpected errors across 302 commands, 23 were inside a command whose outer status indicated success. Compare rows within each batch. The follow-up cannot isolate the effect of editing a single sentence. [Run data](../data/02-synthetic.json)

## 3. Fewer retries and a correct delivery are different outcomes

Five real project modules, three rounds each, three approaches per round. The tasks involved manifests, frame selection, web timing, video export and Git maintenance. Media and Git history were synthetic. That gives 15 matched triples on 45 copies.

![Unexpected errors fell from 57 to 36 to 31. Expanded passes were 13, 13 and 12 out of 15.](../figures/projects.svg)

| Approach | Errors | Retries | Commands | Original pass | Expanded pass |
|---|---:|---:|---:|---:|---:|
| Usual | 57 | 53 | 277 | 15/15 | 13/15 |
| Full revision | 36 | 35 | 248 | 15/15 | 13/15 |
| Short local guide | 31 | 31 | 239 | 15/15 | 12/15 |

The added check covered all nine frame-selection scripts. Seven rejected a negative compound argument safely but printed the wrong language for the error. No wrong images were produced. Those seven count as misses only under the expanded rule. Repairs were scored separately. [Project rows](../data/03-projects.json)

## 4. Follow the interpreter across environments

In the [review of 124 incidents](../data/04-incident-counts.json) from phase 3, executor refusals accounted for 47, agent self-tests for 36, interpreter selection for 19, quoting or syntax for 9, paths for 6 and encoding for 4. Implementation, editing and one unresolved case contributed one each. Of 119 retries, 41 also had an error.

All 24 new scripts passed in their original environment. Across four combinations of shell and executable search order, 8/8 usual, 6/8 fixed-guide and 8/8 project-aware scripts passed everywhere. The [matrix](../data/04-environments.json) covers 465 passes in 480 checks. Two scripts depended on where PowerShell was installed or which Python came first. Changing one interpreter-selection line in each copy recovered all 15 failures in a separate diagnostic. This isolates a mechanism in those scripts. It does not assign blame to the prompt alone.

## 5. A recommendation to stop can be wrong

After nine calibration examples, we held out 44 historical actions. A preflight rule suggested stopping on 4/14 known faults, all involving an empty executor setting. It gave six warnings on uncertain actions. No request was actually blocked. A post-run diagnostic caught 13/14 but flagged 4/24 reasonable actions. Six uncertain actions stayed outside both rates. [Holdout](../data/05-holdout.json)

With explicit artifact expectations, 11 faulty and 7 acceptable [fixtures](../data/05-artifacts.json) were classified correctly. In a real test, a standalone `--%` disappeared during argument expansion and eight values became ten despite a successful exit. The agent caught it during its own checks before delivery. In another case, comparing whitespace in a structured receipt created a false alarm. A separate case had a damaged final character in a secondary message while the main artifact was correct.

Three of four pilot runs saw rehearsal code. We kept that batch separate. In the four-run repeat both groups passed 2/2, with two incidents and two retries per group. Total tokens fell 22.83% with feedback across the two tasks, but rose 11.60% on subtitles. [Pilot and repeat](../data/05-pairs.json)

## 6. A reminder with a confounder

Two tasks, lookup and print preparation, compared a 152-character Chinese baseline with the same text plus 86 characters. All four submissions passed. The 18 checks were repeated independently on the same outputs. All four contexts contained earlier rehearsal cues. One augmented run read an unrelated table and another tried a nonexistent rehearsal tool. Those observations limit attribution. [Run data](../data/06-pairs.json)

The resulting advice is task-specific. See the [field guide](playbook.md) and the [separate Astra studies](astra.md).
