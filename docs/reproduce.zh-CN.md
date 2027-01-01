# 运行样例和核对数字

[English](reproduce.md) · [首页](../README.zh-CN.md) · [数据字典](../data/README.zh-CN.md)

在 Windows 上准备一份普通文件副本。在有仓库首页文件的根目录打开 PowerShell。本机复验使用 Python 3.12 和 PowerShell 7.7.0。Python 程序只依赖标准库。没有 Windows 启动器时，把命令开头的 `py -3.12` 换成可用的 Python 3.12 解释器实际路径。打开仓库不会自动运行程序。

## 1. 三个独立样例

~~~powershell
py -3.12 -B -X utf8 examples/keep_ids.py
py -3.12 -B -X utf8 examples/exit_status.py
pwsh -NoProfile -NonInteractive -File examples/date_strings.ps1
~~~

意思是依次运行编号、退出状态和时间文本三个示例。

| 示例 | 应该看到什么 |
|---|---|
| [编号开头的零](../examples/keep_ids.py) | 两次都报 3 行。第一次得到 72 和 0，第二次保留 0072 和 0000。脚本看到两种预期结果才算通过。 |
| [退出状态](../examples/exit_status.py) | 子进程以 23 退出。后面再成功打印一次，外层变成 0。先保存子进程状态再返回，外层就是 23。Python 程序验收两种情况。需要能直接启动 PowerShell 7。 |
| [看似日期的字符串](../examples/date_strings.ps1) | 要求 PowerShell 7.5 或更高。本机默认读取时 6 项中有 2 项改变类型或值。指定字符串后 6 项全保留。默认结果可能随版本而变。 |

样例全用合成数据，只在内存中处理或启动固定的本地小程序，不重放历史命令。示例通过表示看到了预期的对照现象。日期样例只强制要求原文模式保留输入。

## 2. 核对数据和图表

~~~powershell
py -3.12 -B -X utf8 tools/verify.py
py -3.12 -B -X utf8 tools/charts.py --check
~~~

意思是先用[复算程序](../tools/verify.py)检查[校验清单](../data/checksums.json)、样本数、配对关系、算术和主要结论，再用[图表程序](../tools/charts.py)只读检查四张图。[配对程序](../tools/pairs.py)按同题同档计算附加组减原组。预期主验 45 份通过，补查后 38 份达标，终版两组总 token 分别为 837,762 和 804,535。图表命令去掉最后的检查参数会重新生成图片。

文件变化或数字不一致会中止核对。先把指出的文件与干净副本比较再下判断。校验时将 Windows 换行统一为单换行，只用于识别这份材料是否改变，不证明作者身份。复算不需要 Git、网络或模型账号。

## 3. 核对范围

可以从所附数据重算分组对照。历史汇总能核对比例，不能还原个人会话。报告中的部分单例是定性观察。示例用新的输入复现故障机制。若要重做模型试验，需要重新准备会话、相当的工具与上下文、原题和独立判分，这套材料不会自动执行这些工作。
