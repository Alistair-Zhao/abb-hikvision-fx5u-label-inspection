<div align="center">

# ABB + 海康视觉 + FX5U 标签检测与贴装
### ABB RAPID + Hikrobot Vision + Mitsubishi FX5U — Label Inspection & Placement

**机器人取签，相机检查颜色与得分；合格贴标，错色或 NG 原位放回。**

**The robot picks a label, the camera checks its color and score, and the robot places it or returns it to the same slot.**

[运行演示 / Demo](01-运行演示/整体运行视频.mp4) · [ABB 主程序 / Robot program](02-ABB机器人程序/MainModule.mod) · [使用说明 / Documentation](06-使用说明/使用指南.md)

</div>

## 项目简介 / Overview

这个仓库记录了我参与搭建的瓶装产品装配工位，使用 **ABB 机器人、海康智能相机和三菱 FX5U PLC**，完成装瓶、加盖和标签贴装。PLC 指定蓝签或白签，相机确认取到的标签是否符合要求，机器人据此贴标或原位放回。

机器人程序使用 ABB RAPID 编写，ABB 通过网线与海康相机进行 TCP Socket 通信。仓库中同时提供 RobotStudio 可读取的机器人模块、GX Works3 的 PLC 工程、海康 SCMVS 相机方案和 MCGS 触摸屏工程。

This repository documents a bottle-assembly cell I helped build with an **ABB robot, a Hikrobot smart camera and a Mitsubishi FX5U PLC**. It loads bottles into boxes, fits lids and applies labels. The PLC requests blue or white; the camera checks the picked label, and the robot either places it or returns it to its original slot.

## 运行演示 / Demo

[![工位运行演示 / Cell in operation](01-运行演示/运行预览.gif)](01-运行演示/整体运行视频.mp4)

[观看完整视频 / Watch the full video](01-运行演示/整体运行视频.mp4) · 约 21 秒 / ~21 seconds

## 系统连接 / System connections

ABB 与海康智能相机通过**网线（以太网）连接**，在该链路上使用 TCP 通信。相机端提供 TCP Server，ABB 发送触发并读取结果；电脑模拟工具只用于独立调试，不是实机运行的必需环节。

The ABB robot and Hikrobot smart camera are connected by Ethernet cable. The camera acts as the TCP server; ABB sends the trigger and receives the result. Desktop simulation is optional.

```mermaid
flowchart TD
    H["MCGS 触摸屏"] -->|"操作与状态，详见原生工程"| P["三菱 FX5U PLC"]
    P -->|"任务与目标颜色 / I/O"| R["ABB 机器人"]
    R -->|"完成信号 / I/O"| P
    R -->|"网线 · TCP · 发送 k"| C["海康智能相机 · TCP Server"]
    C -->|"同一网线 · 返回四字节结果"| R
```

PLC 与机器人信号名和地址须对照[信号表](06-使用说明/信号对应表.md)；PLC 和触摸屏的接口、地址与接线请查看对应工程。TCP 不是安全协议，设备联锁与安全回路须按实际工位验证。

## 从哪里开始 / Start here

| 你想做什么 / Goal | 入口 / Entry |
|---|---|
| 看实际运行 / Watch the cell | 上方演示 GIF 与完整视频 |
| 没有设备，体验报文收发 / Try without hardware | [相机模拟器与测试](辅助调试工具/README.md)，Python 3.11+，无第三方依赖 |
| 理解取签与贴标 / Read robot logic | [程序说明](02-ABB机器人程序/程序说明.md) · [通信协议](02-ABB机器人程序/视觉通信说明.md) |
| 移植到自己的实验设备 / Port to a lab cell | [移植与验证检查表](06-使用说明/移植与验证.md) |
| 提交改进或复现结果 / Contribute | [贡献指南](CONTRIBUTING.md) · [后续方向](ROADMAP.md) |

无设备体验：克隆仓库后，进入“辅助调试工具”目录。先运行测试，再按该目录说明开启两个终端体验相机与客户端。

```bash
git clone https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection.git
cd abb-hikvision-fx5u-label-inspection
cd 辅助调试工具
python -m unittest discover -s tests -v
```

我在原工位完成了下面记录的编译和运行检查。仓库的自动测试只检查 Python 通信工具；其他设备上的运行结果，以及相机的识别准确率，还需要单独测试。具体见[移植与验证](06-使用说明/移植与验证.md)。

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
