# 三菱 FX5U 工程 / Original Mitsubishi FX5U project

**[下载或打开 4.gx3](4.gx3)** — 使用 GX Works3。 / Open with GX Works3.

我在这套工位中用 FX5U 控制工序，向 ABB 指定任务和目标标签颜色。机器人完成后用相应输出反馈；相机结果由 ABB 读取。

The PLC controls the sequence and sends the task and target label color to ABB. The robot reports completion through outputs and reads camera results itself.

| 机器人输入 / Robot input | 含义 / Meaning |
|---|---|
| i9 | 取瓶任务 / Bottle handling |
| i10 | 加盖任务 / Lid placement |
| i11 | 蓝签任务 / Blue-label request |
| i12 | 白签任务 / White-label request |

此表是 ABB 程序里的信号名，不是 FX5U 的物理端子编号。PLC 的具体地址、梯形图与连线须在工程及实际接线中核实。不要把 i11 直接当作 PLC 的 X11。

These are ABB signal names, not FX5U terminal numbers. Confirm PLC addresses, ladder logic and wiring in the native project and actual cell; i11 is not automatically PLC X11.

下载 4.gx3 后，在 GX Works3 中打开，即可查看梯形图、变量和设备参数。GitHub 网页不能直接显示梯形图。

Download 4.gx3 and open it in GX Works3 to view ladder diagrams, variables and device parameters. GitHub does not display the ladder diagrams directly.
