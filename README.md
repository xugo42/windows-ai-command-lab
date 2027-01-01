# Windows AI Command Lab

**[简体中文](README.zh-CN.md)** · [Findings](docs/findings.md) · [GPT-6.3 Astra](docs/astra.md) · [Reproduce](docs/reproduce.md) · [Prompt texts](docs/playbook.md)

An agent exports three rows. The command exits successfully and the count is right. But the warehouse label `0072` is now `72`. Which check would have caught it?

We studied how AI agents run commands on one Windows 10 machine. We tracked retries, inspected the files and arguments that actually arrived, and counted the work added by verification. **Our default on this machine is PowerShell 7, the project's Python interpreter, and a check for any delivery requirement the result leaves unresolved.**

## Try the failure offline

From the repository root, with Python 3.12 and the Windows launcher installed, run

~~~powershell
py -3.12 -B -X utf8 examples/keep_ids.py
~~~

Both exports report three rows. The first drops leading zeros. The second preserves every field. This [small example](examples/keep_ids.py) runs in memory with the standard library. No credentials, model calls or package installation are needed.

## What changed in the experiments?

| Question | Observation | Where to look |
|---|---|---|
| Do shorter instructions help? | On 45 project copies, the short local guide saw 31 unexpected errors versus 57 with the usual approach. All 45 passed the original checks. A later edge case reduced the count to 38. | [Six phases with DeepSeek Flash](docs/findings.md) |
| Can a preflight check catch failures? | It suggested stopping on 4 of 14 known faults. A later diagnostic caught 13 but also flagged 4 of 24 reasonable actions. | [Screening and false alarms](data/05-holdout.json) |
| How often was PowerShell syntax the issue? | Of 10,135 historical Astra commands, 7 failed a static parse. The 525 nonzero exits include expected outcomes. | [Historical scope](docs/astra.md) |
| Did the final guide save work? | With GPT-6.3 Astra, both groups passed 6/6. The guide group ran five additional Python probes. Total token use rose in five pairs and fell in one. | [All six comparisons](docs/astra.md) |

![Adding the guide increased token use in five pairs. A drop of 36,188 tokens in the sixth outweighed those increases.](figures/tokens.svg)

One run per condition. The large decrease coincided with one fewer model request. The counts include cached input. **These trials do not establish consistent savings in time or cost.**

## Use the results

- **Working on Windows?** Start with the [decision table and prompt versions](docs/playbook.md). The tested prompts were in Chinese. English translations are untested.
- **Checking a claim?** See the [methods and model provenance](docs/methods.md), [data dictionary](data/README.md), [offline verification steps](docs/reproduce.md) and [sources](docs/sources.md).
- **Comparing agents?** The DeepSeek and Astra studies used different tasks and designs. A direct model ranking would be misleading.

## License

Original material in this repository is available under the [MIT License](LICENSE). You may use, modify, distribute and sell copies. Keep the copyright and permission notices in copies or substantial portions. Linked projects retain their own terms.
