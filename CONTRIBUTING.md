# Contributing / 参与贡献

如果你在使用时发现问题，或在自己的设备上跑通了，欢迎告诉我。也欢迎直接提交通信代码和文档的改进。开始前阅读 [参与贡献](参与贡献.md) 与 [LICENSE](LICENSE)。

## 适合第一次参与的工作

- 补充实际使用的软件版本、控制器型号及验证结果，没有测试过的版本请注明。
- 改进英文说明、接线解释，或修复文档中的错误。
- 为协议异常提供最小复现步骤，并说明预期行为。

## 提交步骤

1. 较大改动先开 Issue，说明设备、场景和目标。
2. Fork 仓库，在分支中修改；每个 PR 处理一个明确问题。
3. 修改 Python 工具后，在“辅助调试工具”目录运行：

```bash
python -m unittest discover -s tests -v
```

4. PR 写明修改原因、验证方式和结果。分别标注“电脑测试”“厂商软件编译”“实机运行”，未执行的检查明确写未执行。

机器人坐标和信号不能直接替换其他工位参数。不要提交密码、激活文件、破解工具、厂商安装包或未经许可的学校/合作项目资料。

贡献者保留其贡献的权利。提交前应有权按本仓库非商业许可提供该贡献；提交 PR 不代表你同意由我另行商业授权你的贡献。涉及商业授权时需另行确认相关权利人的同意。

English: Submit focused PRs with reproducible evidence. Distinguish desktop tests, vendor compilation and hardware runs. Never upload credentials, activation files or materials you cannot distribute. Contributors retain their rights; a PR does not grant separate commercial licensing rights.
