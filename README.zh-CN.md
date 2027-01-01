# Windows AI 命令可靠性实验室

**[English](README.md)** · [研究发现](docs/findings.zh-CN.md) · [运行示例](docs/reproduce.zh-CN.md) · [实验数据](data/README.zh-CN.md) · [提示词](docs/playbook.zh-CN.md)

> AI 智能体在 Windows 上执行命令究竟有多可靠？涵盖 PowerShell、Git Bash、Python 等环境的实测研究。

**命令显示成功，交付结果仍可能出错。** 在一组 Git Bash 测试里，六次命令都正常退出，六次都把接口地址改成了磁盘路径。只对接口地址前缀关闭路径转换后，六次传参全部正确。

在这台 Windows 10 电脑上，我们继续默认用 PowerShell 7。运行 Python 时优先选项目指定的解释器。需要原样传递的内容，就看接收程序实际拿到了什么。

## 实测发现

| 研究范围 | 结果 |
|---|---|
| [10,135 条历史命令](docs/astra.zh-CN.md) · GPT-6.3 Astra | 只有 7 条没通过外层 PowerShell 命令的静态语法解析。525 次非零退出里包含预期失败。两者都不能直接当作任务失败率。 |
| [45 份项目模块副本](docs/findings.zh-CN.md) · DeepSeek Flash | 短提示组意外报错 31 次，日常组 57 次。45 份交付都通过了原定验收，补查时发现 7 份虽然正确拒绝了坏输入，却没按要求用中文报错。 |
| [两轮共 16 份同题对照](docs/astra.zh-CN.md) · GPT-6.3 Astra | 第一轮用 4 份测试候选提示。第二轮用 12 份测试终版，两组均 6/6 首交达标，附加提示组多做了五次 Python 环境探测。 |

**最终版提示词省 token 了吗？** 五对用量增加，只有一对减少。减少的那一对恰好合并了命令，少发一次模型请求，少用了 36,188 token。

![六对中五对用量增加，另一对减少的数量超过了五对增量之和。](figures/tokens.zh-CN.svg)

统计包含缓存输入，每个条件只测一次。目前没有证据证明能稳定省时或省钱。

## 在本机复现一次静默错误

下面的示例导出两次，回执都写着三行。只有一次保留了编号“0072”。已安装 Python 3.12 和 Windows 启动器的电脑，可以在仓库根目录运行下面一行。

~~~powershell
py -3.12 -B -X utf8 examples/keep_ids.py
~~~

意思是用上面指定的 Python 版本运行[编号示例](examples/keep_ids.py)。它只使用标准库，在内存里完成，无需登录、下载或调用模型。[继续看退出码示例和数据复算](docs/reproduce.zh-CN.md)。

## 继续查看

- **想选命令环境？** 看 [PowerShell、Git Bash 和其他工具的对照](docs/findings.zh-CN.md)与[场景选择表](docs/playbook.zh-CN.md)。
- **想核对实验？** 看[研究设计与模型版本](docs/methods.zh-CN.md)、[六对差值](data/pairs.json)和[参考来源](docs/sources.zh-CN.md)。

研究只在一台电脑上进行，两种模型做的题不同，不能直接排名。提示词实测使用中文原文，英文译文未经测试。

## 许可证

本项目的原创内容采用 [MIT 许可证](LICENSE)。允许使用、修改、分发和商用。复制全部或实质性部分时，请保留版权及许可声明。引用的外部项目沿用各自条款。
