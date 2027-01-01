# Reproduce the examples and check the numbers

[简体中文](reproduce.zh-CN.md) · [Home](../README.md) · [Data dictionary](../data/README.md)

Use a plain copy of this repository on Windows. Open PowerShell in the directory containing the top-level README. The reference run used Python 3.12 and PowerShell 7.7.0. Python tools need only the standard library. If the Windows launcher is absent, substitute the path to a working Python 3.12 interpreter for `py -3.12`. Nothing runs when you open the repository.

## 1. Run three small, standalone examples

~~~powershell
py -3.12 -B -X utf8 examples/keep_ids.py
py -3.12 -B -X utf8 examples/exit_status.py
pwsh -NoProfile -NonInteractive -File examples/date_strings.ps1
~~~

| Example | What should happen |
|---|---|
| [Leading zeros](../examples/keep_ids.py) | Both exports report 3 rows. The first returns 72 and 0. The second keeps 0072 and 0000. The script succeeds when it observes both outcomes. |
| [Exit status](../examples/exit_status.py) | A child exits with 23. After a successful print, the outer shell returns 0. Saving and returning the child status produces 23. The Python harness verifies both cases. Requires PowerShell 7 on the executable search path. |
| [Date-like strings](../examples/date_strings.ps1) | Requires PowerShell 7.5 or later. The reference run changed the type or value of 2 out of 6 default inputs. String mode preserves all 6. The default count may vary with version. |

These examples use synthetic data. They process values in memory or start fixed local child programs. They never replay agent commands. A successful demonstration means the **expected contrast** occurred. For date parsing, only the preserved output is required.

## 2. Check the tables and figures

~~~powershell
py -3.12 -B -X utf8 tools/verify.py
py -3.12 -B -X utf8 tools/charts.py --check
~~~

The [verifier](../tools/verify.py) checks the [manifest](../data/checksums.json), counts, matching, arithmetic and key published figures. Its [pair checker](../tools/pairs.py) subtracts each usual run from its guided match. Expect 45 scheduled passes, 38 expanded passes and final arm token totals of 837,762 and 804,535. The [chart script](../tools/charts.py) checks all four SVG files without writing. Running it without the check flag regenerates them.

A changed file or a failed numerical check should stop verification. Compare the named file with a clean copy before drawing a conclusion. Checksums normalize CRLF to LF and detect changes in this snapshot. They do not certify authorship. Both commands work without Git, network access or model credentials.

## 3. Interpret the boundary

The supplied records support recomputing group comparisons. The historical summary supports checking rates, not recovering the underlying conversations. Some individual cases in the reports are qualitative observations. The example programs reproduce mechanisms using new inputs. Recreating model outputs would require fresh sessions, equivalent tools and contexts, the original tasks and a new evaluation. No such rerun is part of this package.
