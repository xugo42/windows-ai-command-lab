# GPT-6.3 Astra on Windows

[简体中文](astra.zh-CN.md) · [Home](../README.md) · [Methods](methods.md) · [Prompts](playbook.md)

Three studies answer different questions. The first describes past work. The next two compare adding a Chinese prompt to a brief. The tasks changed between studies, so comparing 195 characters against 272 directly would confound wording and task.

## Historical work

From 2026-12-12 through the morning of 2027-01-01 (UTC+8), 52 user-initiated sessions contributed 660 turns with commands on 20 active calendar days. There were 10,135 completed outer commands. The [published aggregates](../data/astra-history.json) show three signals:

- 525 commands (5.18%) exited nonzero. Expected failures and diagnostic tests can do this.
- 7 (0.069%) failed a static parse with PowerShell 7.7.0. This checks the outer text only.
- 16 returned zero while showing an internal diagnostic associated with the same command name. A diagnostic alone cannot establish a failed delivery.

In a subset with multiline input and one identified program, nonzero exits occurred in 9/9 calls by generic name, 10/255 through the Windows launcher and 2/190 with an explicit path. Two observed recoveries kept the business input unchanged while switching how Python was launched. The groups differ in task mix and size. Check which program actually ran before changing a launcher.

## First trial · 195 Chinese characters

One task used two candidate interpreters, two card batches and a required pause. Each effort level had one usual brief and one with the [candidate](../prompts/195.zh-CN.txt). All four passed eight checks each. Every run used three outer commands and four requests. The sum was 592,531 tokens. Both low-effort runs showed garbled intermediate text. The final artifacts and replies were correct. [Four runs](../data/astra-195.json)

## Final trial · 272 Chinese characters

Three new tasks used the [full prompt](../prompts/272.zh-CN.txt). Each task crossed low and high reasoning effort with and without the prompt. The guide group had six runs, as did the usual group.

| Task | What counted as delivery evidence | Observed behavior |
|---|---|---|
| A · Schedule | Latest confirmed revision for one named batch | All four read the brief and the schedule once each. Two low-effort contexts included cues from an old assignment. |
| B · Playlist | Exact UTF-8 lines with a final newline, protected prior file | Each receipt included read-back content, byte equality and prior-file status. All four stopped without another read of the result. |
| C · Item IDs | Exact strings, order and field names | A row count could hide `0072` becoming `72`. All four selected text mode before writing and compared the result with the source. |

The default export was shown to lose digits during calibration. The agents avoided that path. This does not test whether they could repair an existing bad file.

| Six runs per arm | Usual | With guide |
|---|---:|---:|
| First submissions passing | 6/6 | 6/6 |
| Unexpected errors / retries / rework / silent failures | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Repeat checks of an established result | 0 | 0 |
| Outer commands / model requests | 17 / 23 | 16 / 22 |
| Python launches | 6 | 11 |
| Probes / exports / comparisons | 0 / 4 / 2 | 5 / 4 / 2 |
| Sum of turn seconds | 146.323 | 146.162 |
| Sum of command seconds | 2.762 | 3.865 |
| Cached input tokens | 718,270 | 686,865 |
| Uncached input tokens | 117,737 | 115,767 |
| Output tokens | 1,755 | 1,903 |
| Total tokens | 837,762 | 804,535 |

The four guided file tasks added five probes. In C low, two probes overlapped on three modules, but the second also checked an additional module. This is one partial overlap. Treating all five probes as pointless would overstate the finding.

### Each matched change

Guide minus usual. The last four columns count tokens.

| Task · effort | Commands | Probes | Seconds | Cached | Uncached | Output | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| A · low | 0 | 0 | +0.626 | -390 | +789 | +7 | +406 |
| A · high | 0 | 0 | -0.148 | -930 | +1,323 | +20 | +413 |
| B · low | 0 | +1 | +1.058 | -24,123 | +24,968 | +77 | +922 |
| B · high | 0 | +1 | +0.349 | +24,575 | -24,347 | -12 | +216 |
| C · low | 0 | +2 | +0.911 | +2,576 | -1,591 | +19 | +1,004 |
| C · high | -1 | +1 | -2.957 | -33,113 | -3,112 | +37 | -36,188 |

Only C high decreased in total tokens. The usual run used a separate command for comparison. The guided run combined the probe, export and comparison into one command, using one fewer request. Both still checked the output. Together the other five pairs used 2,961 more tokens and took 2.796 more seconds. The full six pairs remain the primary result.

Of the 33,227-token net decrease, 31,405 came from cached input. The difference in summed turn time was 0.161 seconds. Usage is not a price quote. Both file tasks specified a working interpreter and used only the standard library. There is no stable speed or cost estimate here.

[12 run records](../data/runs.json) · [6 paired changes](../data/pairs.json) · [Verify offline](reproduce.md)
