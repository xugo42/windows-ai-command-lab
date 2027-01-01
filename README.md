# Windows AI Command Reliability Lab

**[简体中文](README.zh-CN.md)** · [Findings](docs/findings.md) · [Try the examples](docs/reproduce.md) · [Data](data/README.md) · [Prompt texts](docs/playbook.md)

> How reliably do AI agents execute commands on Windows? Experiments with PowerShell, Git Bash, Python, and more.

**A command can exit successfully and still deliver the wrong result.** In a Git Bash test, all six commands exited normally. All six changed an API route into a filesystem path. Excluding just the route prefix from path conversion preserved the arguments in all six runs.

On our Windows 10 workstation, we kept PowerShell 7 as the default. We use the project's Python interpreter and check what the receiving program actually got when exact values matter.

## What the tests showed

| Evidence | Finding |
|---|---|
| [10,135 historical commands](docs/astra.md) · GPT-6.3 Astra | Only 7 failed a static parse of the outer PowerShell command. The 525 nonzero exits included expected failures. Neither count gives a task failure rate. |
| [45 project copies](docs/findings.md) · DeepSeek Flash | The short guide group recorded 31 unexpected errors versus 57 in the usual group. All 45 submissions passed the original checks. An extra test found 7 scripts that rejected invalid input safely but showed the error in the wrong language. |
| [16 matched runs across two trials](docs/astra.md) · GPT-6.3 Astra | The first 4 runs tested a candidate guide. In the 12-run final trial, both arms passed 6/6. The guide added five Python environment probes. |

**Did the final prompt save tokens?** Five pairs used more. One pair used 36,188 fewer when the agent combined commands and made one fewer model request.

![Token use rose in five pairs. One decrease outweighed all five increases.](figures/tokens.svg)

These totals include cached input. Each condition ran once. The results do not establish consistent time or cost savings.

## Try a silent failure offline

Both exports below report three rows. Only one preserves the item ID `0072`. Run this from the repository root with Python 3.12 and the Windows launcher.

~~~powershell
py -3.12 -B -X utf8 examples/keep_ids.py
~~~

The [example](examples/keep_ids.py) runs in memory with the standard library. No credentials, downloads or model calls. [Check the exit status example and reproduce the tables](docs/reproduce.md).

## Explore the evidence

- **Choosing a shell?** [PowerShell, Git Bash and alternative tools](docs/findings.md) · [Practical decision table](docs/playbook.md)
- **Testing an agent?** [Study design and model versions](docs/methods.md) · [Six paired results](data/pairs.json) · [Sources](docs/sources.md)

The studies used different tasks on one machine. They cannot rank the models. The tested prompts were in Chinese. English translations are untested.

## License

Original material in this repository is available under the [MIT License](LICENSE). You may use, modify, distribute and sell copies. Keep the copyright and permission notices in copies or substantial portions. Linked projects retain their own terms.
