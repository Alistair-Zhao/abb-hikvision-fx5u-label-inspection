# ABB 机器人程序 / ABB robot programs

视觉通信的完整改进版及改动说明见 [视觉通信说明](视觉通信说明.md)：明确区分 NG 与通信故障，并附中文代码注释。当前 MainModule.mod 已采用改进后的视觉通信；原现场程序位于 [旧版备份](旧版备份/README.md)。

See the [vision communication guide](视觉通信说明.md) for strict NG/fault handling and commented code. MainModule.mod now includes the revised vision communication. The original program is in [旧版备份](旧版备份/README.md).

**先读 [程序说明](程序说明.md)，再打开 MainModule.mod。 / Read the routine guide first, then open MainModule.mod.**

| 文件 / File | 是什么 / Purpose |
|---|---|
| [MainModule.mod](MainModule.mod) | 机器人主程序，含工序、通信及现场坐标。 / Main robot program with operations, communication and taught coordinates. |
| [视觉通信说明.md](视觉通信说明.md) | 主版本通信逻辑、加载与验证说明。 / Main-version communication, loading and validation. |
| [旧版备份](旧版备份/README.md) | 历史现场程序，仅供对照或回退。 / Historical field program for comparison or rollback only. |
| [user.sys](user.sys) | reg1～reg5 等变量声明。 / Register and user-data declarations. |
| [EIO.cfg](EIO.cfg) | 原工位 DSQC 652 输入输出配置。 / Original DSQC 652 I/O configuration. |

使用 RobotStudio 或 ABB 示教器查看程序。当前 MainModule.mod 基于 2026-11-23 现场备份完善视觉通信，并已通过 RobotStudio 编译和实机运行验证。user.sys、EIO.cfg 保留原工位配置。若控制器中已经定义了 reg1～reg5，不要重复声明。

View the programs in RobotStudio or on the ABB teach pendant. The current MainModule.mod improves vision communication from the 2026-11-23 field backup and has passed RobotStudio compilation and a physical robot run. user.sys and EIO.cfg retain the original cell configuration. Do not duplicate reg1–reg5 if they are already defined on the controller.

原坐标不能直接用于另一台机器人。先核对实际工具、工件坐标系、负载、信号与工位空间，再在对应 RobotWare 环境检查并低速验证。

Do not run the taught coordinates on another robot unchanged. Check tooling, workobjects, payload, signals and cell geometry, then validate in the matching RobotWare environment and at low speed.
