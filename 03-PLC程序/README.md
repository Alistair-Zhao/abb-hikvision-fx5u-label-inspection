# 三菱 FX5U 原工程 / Original Mitsubishi FX5U project

**[下载或打开 4.gx3](4.gx3)** — 使用 GX Works3。 / Open with GX Works3.

PLC 负责工序控制并向 ABB 指定任务与目标标签颜色。机器人完成后用相应输出反馈；相机结果由 ABB 读取。

The PLC controls the sequence and sends the task and target label color to ABB. The robot reports completion through outputs and reads camera results itself.

| 机器人输入 / Robot input | 含义 / Meaning |
|---|---|
| i9 | 取瓶任务 / Bottle handling |
| i10 | 加盖任务 / Lid placement |
| i11 | 蓝签任务 / Blue-label request |
| i12 | 白签任务 / White-label request |

此表是 ABB 程序里的信号名，不是 FX5U 的物理端子编号。PLC 的具体地址、梯形图与连线须在原工程及实际接线中核实。不要把 i11 直接当作 PLC 的 X11。

These are ABB signal names, not FX5U terminal numbers. Confirm PLC addresses, ladder logic and wiring in the native project and actual cell; i11 is not automatically PLC X11.

4.gx3 保持原文件内容不变。GitHub 只能存储下载，不能直接显示其内部梯形图；需在兼容 GX Works3 环境查看和检查，本次未重新编译或下载至 PLC。

4.gx3 is unchanged. GitHub stores the file but does not render its ladder diagrams. Use compatible GX Works3 software; this publication does not include a new compile or PLC download.
