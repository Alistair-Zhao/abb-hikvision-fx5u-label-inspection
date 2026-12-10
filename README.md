<div align="center">

# ABB + 海康视觉标签检测与贴装
### ABB + Hikrobot Vision — Label Inspection & Placement

**机器人取签，相机检查颜色与得分；合格贴标，错色或 NG 原位放回。**

**The robot picks a label, the camera checks its color and score, and the robot places it or returns it to the same slot.**

[运行演示 / Demo](01-运行演示/整体运行视频.mp4) · [ABB 主程序 / Robot program](02-ABB机器人程序/MainModule.mod) · [使用说明 / Documentation](06-使用说明/使用指南.md)

</div>

## 项目简介 / Overview

这是我搭建的瓶装产品装配工位，使用 **ABB 机器人、海康智能相机和三菱 FX5U PLC**，完成装瓶、加盖和标签贴装。PLC 指定蓝签或白签，相机确认取到的标签是否符合要求，机器人据此贴标或原位放回。

I built this bottle-assembly cell with an **ABB robot, a Hikrobot smart camera and a Mitsubishi FX5U PLC**. It loads bottles into boxes, fits lids and applies labels. The PLC requests blue or white; the camera checks the picked label, and the robot either places it or returns it to its original slot.

## 运行演示 / Demo

[![工位运行演示 / Cell in operation](01-运行演示/运行预览.gif)](01-运行演示/整体运行视频.mp4)

[观看完整视频 / Watch the full video](01-运行演示/整体运行视频.mp4) · 约 21 秒 / ~21 seconds

## 标签检测流程 / Label inspection

**PLC 指定颜色 → ABB 取签 → 相机检测 → 合格贴标 / 错色或 NG 放回原位**

**PLC selects color → Robot picks label → Camera inspects → Place if accepted / Return if wrong color or NG**

- **判定 / Decision:** 颜色与请求一致且得分合格才贴标。 / Placement requires both the requested color and an accepted score.
- **通信 / Communication:** ABB 通过 TCP 发送小写 `k`，接收 `b;1;`、`w;1;`、`b;0;` 或 `w;0;`。 / ABB sends lowercase `k` over TCP and receives one of these four result frames.
- **异常 / Faults:** 非法报文停住，通信错误清理后上报；不将通信异常当作物料 NG。 / Undefined frames stop the program; communication errors are reported after cleanup, rather than treated as material NG.

当前程序使用 **24 个取签位、4 个贴标位**，每次调用处理一个料位。详细逻辑见 [程序说明](02-ABB机器人程序/程序说明.md) 和 [视觉通信说明](02-ABB机器人程序/视觉通信说明.md)。

The program uses **24 pick slots and four placement positions**, processing one slot per call. See the [routine guide](02-ABB机器人程序/程序说明.md) and [vision communication guide](02-ABB机器人程序/视觉通信说明.md) for details.

## 项目文件 / Project files

| 内容 / Component | 文件 / Files | 软件 / Software |
|---|---|---|
| ABB 机器人 / Robot | [MainModule.mod](02-ABB机器人程序/MainModule.mod)、[user.sys](02-ABB机器人程序/user.sys)、[EIO.cfg](02-ABB机器人程序/EIO.cfg) | RobotStudio |
| 三菱 FX5U / Mitsubishi FX5U | [4.gx3](03-PLC程序/4.gx3) | GX Works3 |
| 海康相机 / Hikrobot camera | [kkk.scsln](05-海康相机方案/kkk.scsln) | SCMVS |
| MCGS 触摸屏 / HMI | [4.MCE](04-触摸屏程序/4.MCE) | MCGS |
| 使用说明 / Documentation | [使用指南 / Usage](06-使用说明/使用指南.md) · [信号对应表 / I/O](06-使用说明/信号对应表.md) · [常见问题 / FAQ](06-使用说明/常见问题.md) | GitHub |
| 通信调试 / Communication tools | [相机模拟器与协议测试 / Camera simulator and tests](辅助调试工具/README.md) | Python 3.11+（可选 / optional） |

`02-ABB机器人程序/MainModule.mod` 是当前主程序，视觉部分附中文注释。[旧版备份](02-ABB机器人程序/旧版备份/README.md) 仅供对照和回退，不要与主版本同时加载。

`02-ABB机器人程序/MainModule.mod` is the current program, with Chinese comments on the vision code. The [previous version](02-ABB机器人程序/旧版备份/README.md) is for comparison or rollback; do not load both versions together.

## 使用与验证 / Use and validation

我已于 **2026-12-10** 完成当前主程序的 RobotStudio 编译检查和实机运行，均通过。电脑端协议测试单独运行：

I checked compilation in RobotStudio and ran the current program successfully on my robot on **2026-12-10**. The desktop protocol tests run separately:

[![Protocol tests](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml/badge.svg)](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml)

用于其他工位时，请按自己的信号表与实际接线调整程序，并核对工具、坐标、网络和相机参数，再低速验证。接线可参考 [本项目 ABB 信号表](06-使用说明/本项目ABB信号表.docx)。设备正常运行不依赖 Python。

For another cell, adapt the program to its signal table and wiring, check tooling, coordinates, networking and camera settings, then validate at low speed. The [project signal sheet](06-使用说明/本项目ABB信号表.docx) is provided as a reference. Python is not required to run the equipment.

## 反馈与使用范围 / Feedback and permissions

[问题反馈 / Issues](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/issues) · [参与贡献 / Contributing](参与贡献.md) · [使用范围 / Usage terms](使用范围与声明.md) · [更新记录 / Changelog](更新记录.md)

本项目源码公开，采用[自定义非商业使用许可](LICENSE)：允许非商业学习、研究、修改及免费分享；商业用途须事先联系作者并获得明确书面授权。商业授权请通过 [GitHub Issues](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/issues) 咨询。仓库不包含厂商软件安装包、控制器授权或整机恢复备份。本许可不属于 OSI 意义上的开源许可证。

Source available under a [custom noncommercial license](LICENSE). Noncommercial learning, research, modification and free redistribution are permitted under its terms. Commercial use requires prior explicit written authorization; contact the author through GitHub Issues. Vendor installers, controller licenses and full recovery backups are excluded. This is not an OSI-approved open-source license.
