# Windows AI 命令可靠性实验

**[English](README.md)** · [六阶段发现](docs/findings.zh-CN.md) · [GPT-6.3 Astra 研究](docs/astra.zh-CN.md) · [离线复现](docs/reproduce.zh-CN.md) · [提示词](docs/playbook.zh-CN.md)

AI 导出了三行数据，程序正常退出，行数也对。可仓库标签上的“0072”变成了“72”。怎样检查才能发现这个错误？

我们在一台 Windows 10 电脑上记录 AI 执行命令时的重试，核对实际收到的参数和文件，也统计验证本身增加的工作。**这台电脑继续用 PowerShell 7，Python 优先按项目选。交付时，只补查现有结果还没证明的要求。**

## 先在本地看一次错误

安装过 Python 3.12 和 Windows 启动器的电脑，在仓库根目录运行下面一行。

~~~powershell
py -3.12 -B -X utf8 examples/keep_ids.py
~~~

意思是用已选的解释器运行[编号演示](examples/keep_ids.py)。两次导出都报告三行，第一次丢掉了开头的零，第二次逐项保留。示例只在内存里运行，使用标准库，无需账号、模型调用或额外安装依赖。

## 实测发现

| 问题 | 观察到的结果 | 查看证据 |
|---|---|---|
| 短提示有用吗？ | 45 份项目模块副本中，本机短版意外报错 31 次，日常组 57 次。原定主验 45 份都过，追加边界检查后剩 38 份达标。 | [DeepSeek Flash 六阶段](docs/findings.zh-CN.md) |
| 预检能提前抓住错误吗？ | 14 次明确故障中，预检只对 4 次建议停止。事后诊断抓到 13 次，也误报了 24 次合理操作中的 4 次。 | [留出数据](data/05-holdout.json) |
| 有多少是 PowerShell 语法问题？ | Astra 历史记录中 10,135 条命令有 7 条没通过静态解析。525 次非零退出还包括预期结果。 | [取样与局限](docs/astra.zh-CN.md) |
| 最终版能省下多少工作？ | GPT-6.3 Astra 两组均 6/6 首交正确。附加组多了五次 Python 预检，六对中五对总 token 增加，一对减少。 | [六对完整结果](docs/astra.zh-CN.md) |

![六对中五对用量增加，另一对少了 36,188 token，超过其余五对的增量之和。](figures/tokens.zh-CN.svg)

每个条件只有一份。降幅最大的一对恰好少了一次模型请求，统计还包含缓存输入。**目前没有证据说明能稳定省时或省钱。**

## 怎样使用这些结果

- 日常使用先看[场景选择表与提示词版本](docs/playbook.zh-CN.md)。实测使用中文原文，英文译文未测。
- 想核对结论，可以看[方法和模型来源](docs/methods.zh-CN.md)、[数据字典](data/README.zh-CN.md)、[离线复算步骤](docs/reproduce.zh-CN.md)和[参考来源](docs/sources.zh-CN.md)。
- 两种模型对应的任务和试验设计不同，不能直接给模型排名。

本版收录筛选过的匿名数据和自编样例。尚未选定许可证。
