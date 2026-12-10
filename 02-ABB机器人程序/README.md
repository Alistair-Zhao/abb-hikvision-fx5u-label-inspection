# ABB 机器人程序 / ABB robot programs

视觉通信的完整改进版及改动说明见 [视觉改进版](视觉改进版/README.md)：明确区分 NG 与通信故障，并附中文代码注释。原现场文件保留。

See the [revised vision version](视觉改进版/README.md) for strict NG/fault handling and commented code. The original field files are retained.

**先读 [程序说明](程序说明.md)，再打开 MainModule.mod。 / Read the routine guide first, then open MainModule.mod.**

| 文件 / File | 是什么 / Purpose |
|---|---|
| [MainModule.mod](MainModule.mod) | 机器人主程序，含工序、通信及现场坐标。 / Main robot program with operations, communication and taught coordinates. |
| [user.sys](user.sys) | reg1～reg5 等变量声明。 / Register and user-data declarations. |
| [EIO.cfg](EIO.cfg) | 原工位 DSQC 652 输入输出配置。 / Original DSQC 652 I/O configuration. |

使用 RobotStudio 或 ABB 示教器查看程序。MainModule.mod 与 user.sys 来自我这套设备的 2026-11-23 备份，EIO.cfg 保存对应的输入输出配置。若控制器中已经定义了 reg1～reg5，不要重复声明。

View the programs in RobotStudio or on the ABB teach pendant. MainModule.mod and user.sys come from my cell's 2026-11-23 backup; EIO.cfg contains its input/output configuration. Do not duplicate reg1–reg5 if they are already defined on the controller.

原坐标不能直接用于另一台机器人。先核对实际工具、工件坐标系、负载、信号与工位空间，再在对应 RobotWare 环境检查并低速验证。

Do not run the taught coordinates on another robot unchanged. Check tooling, workobjects, payload, signals and cell geometry, then validate in the matching RobotWare environment and at low speed.
