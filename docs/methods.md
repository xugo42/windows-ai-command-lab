# Methods, model provenance and limits

[简体中文](methods.zh-CN.md) · [Home](../README.md) · [Sources](sources.md)

## What was tested

The question was whether changing the shell, the instructions or the verification step would reduce retries and wrong deliveries on a Windows workstation. We used separate working directories and fresh sessions for matched tasks. This is logical separation on one host. It cannot guarantee isolation from client-supplied context.

| Study | When, UTC+8 | Model and service | Unit |
|---|---|---|---|
| Phases 1–6 | 2026-12-31 to 2027-01-01 | DeepSeek Flash via MiniMax M Plan, mainly high reasoning effort | Replays, agent submissions and diagnostic checks reported separately |
| Astra history | 2026-12-12 to 2027-01-01 | GPT-6.3 Astra via a third-party provider, mixed settings | Completed outer commands in user sessions |
| Astra matched tasks | 2027-01-01 | GPT-6.3 Astra via a third-party provider, low and high | Four runs on one task, then twelve on three different tasks |

DeepSeek is the model developer for the main study. MiniMax provided the service. MiniMax [announced a self-hosted deployment](https://mp.weixin.qq.com/s/yLXeZeFQT92hgd_L92ntuw) of DeepSeek V4.1 Flash 1214. Its [platform listing](https://platform.minimaxi.com/docs/pricing/overview) and the [DeepSeek update log](https://api-docs.deepseek.com/updates) support that version attribution. The client recorded the alias `DeepSeek-Flash`. We could not independently inspect weights, numerical precision, server routing or changes between requests.

For Astra, we checked the client-reported model and effort settings. The provider's backend routing was outside our observation. The final matched trial used Windows 10, PowerShell 7.7.0, Python 3.12.10 and Codex client build 0.174.0-alpha.17. The historical records need not share those exact versions. Reviewer activity is separate from scored responses.

## Study design

1. **Argument transfer.** Replays separate scripts free to choose their implementation from scripts required to pass arguments directly. Three nonconforming submissions accounted for 30 excluded replays, including successes and failures. The 72 retained replays comprise 42 free and 30 direct runs.
2. **Instructions.** Each batch paired usual and guided work on manifests, argument forwarding and a multi-step edit with a required pause. Five rounds formed the main batch. Two more used fresh inputs and a revised guide.
3. **Project copies.** Each of 15 blocks had the usual brief, the full revised guide and a short local variant retaining the shell, a fixed interpreter and UTF-8. Six pilot submissions remained in the 45. A follow-up check was added only for frame selection. The original grade remains available.
4. **Portability.** Two dependency tasks crossed four environments and three approaches. Each submitted script was checked with five inputs in each environment. E1 used the existing PowerShell 7.7 search order with a Windows app alias first. E2 preferred Python 3.12.10 with PyYAML 6.0.3. E3 preferred Python 3.12.16 with PyHumps 3.8.0. E4 kept E3's order and used Windows PowerShell 5.1. Only E3 versus E4 varied the shell alone.
5. **Screening.** Calibration and holdout were separated by task, failure chain and near-duplicates. Only pre-execution evidence was available to the preflight check. Reviewers separated intended behavior from observed failure. A recommendation never took control of execution. The later paired exercise compared the project guide with added feedback.
6. **Reminder.** Each of two tasks paired the project guide with the guide plus a conditional reminder. The client supplied prior cues despite fresh sessions. Phase 4.5 was archival work with no additional observations.

## Astra selection and scoring

History included completed PowerShell executions from user-initiated sessions. We excluded the study itself and out-of-scope rounds. There were 20 dates with observations. A stopped action without a completed event is outside this denominator. Static parsing did not run the historical commands. We did not regrade every historical delivery.

The final trial fixed tasks, stopping rules and scoring before dispatch. Each task had four independent directories. Only two briefs contained the full Chinese guide. Within a reasoning level, the planned treatment was the extra text. Dispatch order was interleaved. Nine calibration cases tested the grader. The four lookup runs counted toward the total after checking identity, usage and grading. The cap was six outer commands per run. No failed submission was replaced.

For lookup, the reply, input preservation and file set were checked. File tasks added output content and an execution record. This yields 52 checks across 12 submissions. A second implementation reread the same outputs. The agent's claim alone never decided a grade. Two lookup contexts contained older dispatch cues. We saw no evidence of current answers in those cues but cannot rule out influence.

## Counting rules

- A **first pass** is the first submitted result meeting the stated checks. An agent can correct errors before submitting.
- An **incident** is an unexpected execution or self-test failure. An intended negative test or agreed pause can return nonzero. A **retry** repeats the failed objective. Rewriting a wrong output counts as rework.
- A **silent failure** means a wrong deliverable presented as successful. An intermediate command with an error masked by exit status zero is a separate signal.
- A **repeat check** targets a previously established, unchanged result with no new requirement or ambiguity. A partly overlapping dependency probe is reported separately.
- One outer command may launch several processes. Turn durations include waiting. Adding concurrent durations does not measure elapsed wall time. Total tokens are cached input plus uncached input plus output. Reported reasoning detail was zero in the Astra trials, so the effort classification uses client settings.

## Where the evidence stops

Each final trial condition has one observation. Cache state, client behavior and task complexity vary. No billing records were used. Only the released tables and synthetic examples are reproducible here. A useful follow-up would repeat matched tasks across hosts, vary interpreter availability and require readable intermediate text. The English translations and a proposed lighter preflight rule have not been tested or deployed.
