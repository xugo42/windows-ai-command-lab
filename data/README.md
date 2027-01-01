# Reading the tables

[简体中文](README.zh-CN.md) · [Home](../README.md) · [Verify](../docs/reproduce.md) · [Methods](../docs/methods.md)

All tables use UTF-8 JSON. Rows have no session identifiers. A task name or block is local to its table. Counts below refer to the released observations. Repeated checks on one result never create extra submissions.

| File | Unit and interpretation |
|---|---|
| [01-replay](01-replay.json) | 12 task and environment combinations, each summarizing six script replays. Direct requires literal argument transfer. Free allows the script to choose its method. A false success is a normal exit with a wrong result. |
| [02-synthetic](02-synthetic.json) | 42 submissions. Within each batch, base is usual behavior and guide is the instruction under test. Masked counts errors inside apparently successful commands. |
| [03-projects](03-projects.json) | 45 submissions. A block matches one module and round across three approaches. The extra check is null outside the nine applicable scripts. Expanded pass requires an original pass and no failed extra check. |
| [04-incident-counts](04-incident-counts.json) | Reviewed causes and retry totals from the phase 3 commands. One primary category per incident. |
| [04-environments](04-environments.json) | 24 submitted scripts. Pass counts are in E1–E4 order, each from 0 to 5. Portable means all 20 checks passed. Blocks combine one library task and original environment. Library A uses PyHumps, B uses PyYAML. |
| [05-holdout](05-holdout.json) | 44 actions grouped by adjudicated label. Warning, stop suggestion and post-run flag are different observations. No action was actually blocked by the proposed check. |
| [05-artifacts](05-artifacts.json) | 18 synthetic cases. Expected and flagged indicate whether there was any reportable defect. |
| [05-pairs](05-pairs.json) | Eight submissions split between rehearsal-exposed pilot and repeat. Each has two tasks with usual and feedback conditions. |
| [06-pairs](06-pairs.json) | Four submissions. Old hints indicate prior rehearsal cues. Deviation denotes behavior outside the requested scope. |
| [astra-history](astra-history.json) | Aggregates only. The multiline subset groups calls by generic command, Windows launcher or explicit executable. No per-user trajectory is included. |
| [astra-195](astra-195.json) | Four matched runs. The process hint describes intermediate text, independent of final artifact quality. |
| [272-character runs](runs.json) | Twelve final trials. Case labels combine A/B/C, low/high effort and base/guide. Python launches equal probes plus exports plus content comparisons. A partial overlap denotes one probe rechecking some modules while adding another. |
| [pairs](pairs.json) | Six matched differences in the same units, guide minus base. Negative token changes mean fewer reported tokens. |
| [checksums](checksums.json) | SHA-256 for released data, example code, prompts, scripts and figures. Newlines normalized. The manifest excludes itself. |

**Units.** Where present, `first` or `passed` records first submission success. `commands` counts outer command events. `requests` counts model requests. `seconds` is turn time, `command_ms` is cumulative command duration in milliseconds. `cached`, `fresh`, `output` and `total` count cached input, uncached input, output and their sum. Boolean values and 0/1 indicators denote absence or presence. A timing difference across conditions is not a benchmark for a specific processor or service.

This selection omits conversations, raw commands, real project files and exact timelines. Readers can recalculate the comparisons, but cannot reconstruct intent or independently rescore private deliveries from these rows.
