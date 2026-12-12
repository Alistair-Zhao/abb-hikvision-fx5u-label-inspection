# 后续改进 / Roadmap

目前能对照的资料有[原工位运行视频](01-运行演示/README.md)、[主程序验证记录](06-使用说明/移植与验证.md)和[电脑通信测试](辅助调试工具/README.md)。下面几项还缺现场记录，我准备按这个顺序补充。

| 顺序 | 要补的内容 | 记录方式 |
|---|---|---|
| 1 | 设备和软件版本 | 列出控制器、RobotWare、相机型号和各工程软件版本，分别注明能否打开、编译和实机运行 |
| 2 | PLC 与触摸屏对照 | 从一个蓝签请求开始，对照梯形图、触摸屏变量和 ABB 完成信号，标出退回后的处理条件 |
| 3 | 检测效果 | 按蓝签、白签、低分样本和空位分别记录样本数、实际报文与误判情况 |
| 4 | 连续运行与异常恢复 | 记录运行次数、超时或断线时的料位、恢复前后的计数与实际动作 |

已在其他工位试过的朋友，欢迎通过[反馈入口](参与贡献.md)告诉我设备型号、改过的地方和实测结果。请只分享有权公开的资料。

I plan to document tested versions, trace a request through the PLC and HMI, and collect inspection and recovery results. If you have tried the project on another cell, please [share your setup and results](参与贡献.md) without confidential data.
