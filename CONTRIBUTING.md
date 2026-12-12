# Contributing / 参与贡献

发现问题可以先看[反馈入口](参与贡献.md)。如果已经改好了代码或文档，欢迎直接提 PR。请先阅读[使用许可](LICENSE)。

## 适合第一次参与的工作

- 补充实际使用的软件版本、控制器型号及验证结果，没有测试过的版本请注明。
- 改进英文说明、接线解释，或修复文档中的错误。
- 为协议异常提供最小复现步骤，并说明预期行为。

## 提交步骤

1. 较大改动先开 Issue，说明设备、场景和目标。
2. Fork 仓库，在分支中修改；每个 PR 处理一个明确问题。
3. 修改 Python 工具后，进入 `辅助调试工具` 目录，执行 `python -m unittest discover -s tests -v`。
4. 写清改了哪些文件，分别列出电脑测试、厂商软件检查和实机运行的结果。没有做过的检查标注“未测”。

## 提交前核对

- 改报文处理时，请给出输入、预期结果和对应测试。报文无效、通信失败、物料 NG 要分开说明。
- 改信号或工序时，请附上修改前后的对应关系。原始工程有改动时，说明版本差异和涉及的点位。
- 改说明文档时，请点开相对链接，并同步核对中英文术语。

机器人坐标和信号不能直接替换其他工位参数。不要提交密码、激活文件、破解工具、厂商安装包或未经许可的学校/合作项目资料。

贡献者保留其贡献的权利。提交前应有权按本仓库非商业许可提供该贡献；提交 PR 不代表你同意由我另行商业授权你的贡献。涉及商业授权时需另行确认相关权利人的同意。

## Submitting a change

Keep each PR focused. For Python changes, run `python -m unittest discover -s tests -v` from `辅助调试工具`. Report desktop tests, vendor checks and hardware runs separately. Mark untested items explicitly. Never upload credentials, activation files or materials you cannot distribute. Contributors retain their rights. A PR does not grant separate commercial licensing rights.
