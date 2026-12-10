# 旧版备份 / Previous field version

我把改进前的现场 MainModule.mod 留在这里，内容未经修改，仅供历史对照或回退。正常阅读和使用请打开 [当前主程序](../MainModule.mod) 与 [视觉通信说明](../视觉通信说明.md)。

This directory preserves the unchanged previous field MainModule.mod for comparison or rollback. For normal use, open the [current main program](../MainModule.mod) and [vision communication guide](../视觉通信说明.md).

旧版没有主版本新增的严格报文校验、显式连接及接收超时和完整通信错误清理。两个版本模块名称均为 MainModule，不要同时加载。

The previous version lacks the main version's strict frame validation, explicit connect/receive timeouts and full communication-error cleanup. Both modules are named MainModule; do not load them together.
