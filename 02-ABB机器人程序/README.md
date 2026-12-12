# ABB 机器人程序 / ABB robot programs

从 [MainModule.mod](MainModule.mod) 里的 `main` 开始看。想跟一遍蓝签任务，可以按 `i11 → k2 → s` 的顺序读。收到 `b;1;` 后，`k2` 才调用 `k4` 贴标。白签任务从 `i12 → k3` 开始。

Start at `main`. For a blue label, follow `i11 → k2 → s`. Only `b;1;` leads to `k4` for this request. The white-label path starts at `i12 → k3`.

[工序与计数 / Routines](程序说明.md) · [相机通信 / Camera protocol](视觉通信说明.md) · [信号对应表 / I/O](../06-使用说明/信号对应表.md)

| 文件 / File | 是什么 / Purpose |
|---|---|
| [MainModule.mod](MainModule.mod) | 机器人主程序，含工序、通信及现场坐标。 / Main robot program with operations, communication and taught coordinates. |
| [原版程序](旧版备份/README.md) | [运行视频](../01-运行演示/README.md)录制时使用的版本。 / Version shown in the video. |
| [user.sys](user.sys) | reg1～reg5 等变量声明。 / Register and user-data declarations. |
| [EIO.cfg](EIO.cfg) | 原工位 DSQC 652 输入输出配置。 / Original DSQC 652 I/O configuration. |

使用 RobotStudio 或 ABB 示教器查看程序。当前 MainModule.mod 基于 2026-11-23 现场备份完善视觉通信，并已通过 RobotStudio 编译和实机运行验证。user.sys、EIO.cfg 保留原工位配置。若控制器中已经定义了 reg1～reg5，不要重复声明。

View the programs in RobotStudio or on the ABB teach pendant. The current MainModule.mod improves vision communication from the 2026-11-23 field backup and has passed RobotStudio compilation and a physical robot run. user.sys and EIO.cfg retain the original cell configuration. Do not duplicate reg1–reg5 if they are already defined on the controller.

原坐标不能直接用于另一台机器人。先核对实际工具、工件坐标系、负载、信号与工位空间，再在对应 RobotWare 环境检查并低速验证。

Do not run the taught coordinates on another robot unchanged. Check tooling, workobjects, payload, signals and cell geometry, then validate in the matching RobotWare environment and at low speed.
