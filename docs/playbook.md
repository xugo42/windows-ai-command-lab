# When should an agent check again?

[简体中文](playbook.zh-CN.md) · [Home](../README.md) · [Evidence](findings.md) · [Astra](astra.md)

Start with one question. **Which requirement is still unproven?** A confirmation that three rows were written establishes the count. It cannot establish that the first ID kept its leading zeros.

## A short option for a project brief

> Use PowerShell 7 on Windows unless the project requires a different shell. Prefer the project's Python interpreter. Stop a lookup once you have the answer. For a delivery, use evidence you already have and check only missing requirements. If a write has an uncertain outcome, check what took effect before retrying.

This is a new, untested summary. Try it on one task by appending it to the brief. Omit it on the next task to roll back. No startup file or global setting needs to change.

| Situation | What to do | When to stop |
|---|---|---|
| Read-only lookup | Read the specified scope. Resolve ties using the requested version or status. | The evidence answers the question. |
| Known Python, safe task using only the standard library | Consider letting a normal first run confirm the interpreter. | The program started and the expected output is present. This lighter rule is untested. |
| Ambiguous interpreter or uncertain dependency | Check the actual executable and the imports needed for this task. Reuse that path until the environment changes. | The selected interpreter starts and the imports succeed. |
| Arbitrary strings, spaces, Unicode or empty arguments | Use separate arguments. When a special marker could be reinterpreted, consider the .NET ProcessStartInfo.ArgumentList API. Match the sender and receiver encodings. | The target received the expected values, in order. |
| Existing files or format constraints | Compare the relevant fields or bytes. For exact text, include encoding and newline rules. | A trustworthy receipt or direct observation proves each requirement. |
| A pause, dry run or deliberately invalid input | Preserve the status of the actual process. Check that a prohibited write did not happen. | The agreed status and side effects match, even with a nonzero exit. |
| Timeout after a write | Look for the file or transaction result before repeating the operation. | The requested effect is established or the unresolved outcome is reported. |

## Which tool?

PowerShell 7 fits the tested workstation. Choose Git Bash for existing Bash workflows. On Windows, an argument beginning with a slash may be converted before a native program sees it. Test a real path alongside a literal route and scope any exclusion to that invocation. Keep CMD for batch files that require it and Windows PowerShell 5.1 for legacy modules. There was no matched speed comparison for CMD or comprehensive WSL trial.

We would not switch all tasks to niubash or fauxnix based on these [limited compatibility tests](findings.md). A simple warning for an empty executor field is a plausible local improvement. A global blocker lacks support here. A structured receipt that reports actual fields, prior-file state and exit status has more direct value for tasks with explicit delivery constraints.

## Prompt versions

| Use in the study | Tested Chinese text | English rendering, untested |
|---|---|---|
| Project-aware guide in phases 4–6 | [152 characters](../prompts/project.zh-CN.txt) | [Project guide](../prompts/project.en.txt) |
| Phase 6 addition to that guide | [86 characters](../prompts/reminder.zh-CN.txt) | [Reminder](../prompts/reminder.en.txt) |
| First Astra trial, four runs | [195 characters](../prompts/195.zh-CN.txt) | [Candidate](../prompts/195.en.txt) |
| Final Astra trial, twelve runs | [272 characters](../prompts/272.zh-CN.txt) | [Final study text](../prompts/272.en.txt) |

These are historical treatments. The project guide assumes a known executor and a verified shell. Only the guided side received the relevant addition. The 272-character Chinese text included a first-use preflight, so keep it intact if comparing with that study. The lighter suggestion above has no paired results.
