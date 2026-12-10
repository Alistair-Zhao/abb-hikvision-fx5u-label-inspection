# ABB 机器人原程序 / Original ABB robot programs

**先读 [程序说明](程序说明.md)，再打开 MainModule.mod。 / Read the routine guide first, then open MainModule.mod.**

| 文件 / File | 是什么 / Purpose |
|---|---|
| [MainModule.mod](MainModule.mod) | 完整活动主模块，含工序、通信及现场坐标。 / Active main module with operations, communication and taught coordinates. |
| [user.sys](user.sys) | reg1～reg5 等变量声明。 / Register and user-data declarations. |
| [EIO.cfg](EIO.cfg) | 原工位 DSQC 652 输入输出配置。 / Original DSQC 652 I/O configuration. |

来源为作者确认的 2026-11-23 备份。三份文件内容均未修改。可用 RobotStudio 或对应控制器查看；这是程序和 I/O 节选，不是完整恢复备份。已有 reg 声明时不要重复加载。

These unchanged files come from the author-confirmed 2026-11-23 backup. View them in RobotStudio or the matching controller. They are program/I/O extracts, not a full recovery backup; do not duplicate existing register declarations.

原坐标不能直接用于另一台机器人。先核对实际工具、工件坐标系、负载、信号与工位空间，再在对应 RobotWare 环境检查并低速验证。

Do not run the taught coordinates on another robot unchanged. Check tooling, workobjects, payload, signals and cell geometry, then validate in the matching RobotWare environment and at low speed.
