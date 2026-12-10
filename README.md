<div align="center">

# ABB + 海康视觉：标签检测与自动贴装
### ABB + Hikrobot Vision: Label Inspection & Placement

**PLC 下任务，机器人取标签，相机检查颜色；合格贴上，不合格放回原位。**

**The PLC requests a label color. The robot picks a label, the camera checks it, and the robot either places it or returns it to its original slot.**

[看运行视频 / Demo](01-运行演示/整体运行视频.mp4) · [新手从这里开始 / Start here](06-新手使用说明/从哪里开始.md) · [机器人程序 / Robot programs](02-ABB机器人程序/) · [常见问题 / FAQ](06-新手使用说明/常见问题.md)

[![Optional protocol tests](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml/badge.svg)](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml)

</div>

## 🎬 先看效果 / See it in action

[![设备实际运行预览 / Real equipment preview](01-运行演示/运行预览.gif)](01-运行演示/整体运行视频.mp4)

**[打开完整原视频 / Open the full original video](01-运行演示/整体运行视频.mp4)** · 约 21 秒 / approximately 21 seconds

点击预览可打开完整视频；网页不能播放时，请下载观看。

Click the preview to open the full video. Download it if your browser cannot play it.

## 这套设备做什么？ / What does it do?

这是我搭建的瓶装产品装配工位，用来完成瓶子装盒、加盖和标签贴装。PLC 指定蓝签或白签，ABB 吸取后送到固定拍照位置；海康相机检查颜色及合格状态。**颜色正确且合格就贴标，错色或 NG 就放回刚才的取料位置。**

I built this cell to load bottles into boxes, fit lids and apply labels. The PLC selects blue or white. The ABB robot presents the picked label to a fixed camera position. **A matching, accepted label is placed; a wrong-color or NG label is returned to the same pick slot.**

```mermaid
flowchart LR
    A[PLC 指定颜色 / Select color] --> B[ABB 吸取标签 / Pick label]
    B --> C[海康相机检查 / Camera inspection]
    C --> G{有效报文? / Valid frame?}
    G -->|是 / Yes| D{颜色正确且合格? / Match and OK?}
    G -->|通信异常 / Communication fault| H[停止并排查 / Stop and diagnose]
    D -->|是 / Yes| E[贴到产品上 / Place on product]
    D -->|错色或 NG / Wrong color or NG| F[原位放回 / Return to pick slot]
```

**正常运行只需要 PLC、ABB 机器人、海康相机和触摸屏，不需要 Python。**

**The cell runs with the PLC, ABB robot, Hikrobot camera and HMI. Python is optional.**

## 📁 我要看哪个文件？ / Where should I look?

| 想了解什么 / Your goal | 点击这里 / Open this | 里面是什么 / Contents |
|---|---|---|
| 先看效果 / See the result | [01-运行演示](01-运行演示/) | 实机视频与动图 / Real video and preview |
| 看机器人代码 / Read robot code | [02-ABB机器人程序](02-ABB机器人程序/) | MainModule.mod、user.sys、EIO.cfg |
| 看 PLC 逻辑 / Inspect PLC logic | [03-PLC程序](03-PLC程序/) | FX5U 的 4.gx3 / GX Works3 project |
| 看触摸屏 / Inspect the HMI | [04-触摸屏程序](04-触摸屏程序/) | MCGS 的 4.MCE / HMI project |
| 看相机方案 / Inspect camera setup | [05-海康相机方案](05-海康相机方案/) | SCMVS 的 kkk.scsln / Camera solution |
| 不知道怎么开始 / New to the project | [06-新手使用说明](06-新手使用说明/从哪里开始.md) | 打开方式、信号、常见问题 / Opening files, signals and FAQ |
| 在电脑模拟通信 / Simulate communication | [辅助调试工具](辅助调试工具/) | 可选工具，初学者可跳过 / Optional; beginners can skip |

每个文件夹中的 README.md 都是该文件夹的说明。术语不熟悉时可查看 [常用词解释](06-新手使用说明/常用词解释.md)。

Each folder has a README.md explaining its files. See the [glossary](06-新手使用说明/常用词解释.md) for unfamiliar terms.

## 🧩 设备与软件 / Hardware and software

| 设备 / Component | 负责什么 / Role | 打开工程的软件 / Software |
|---|---|---|
| 三菱 Mitsubishi FX5U | 安排工序、指定目标颜色 / Sequence and target color | GX Works3 |
| ABB 机器人 / Robot | 取瓶、加盖、取签、放回、贴标 / Handling and placement | RobotStudio / ABB controller |
| 海康 Hikrobot MV-SC3016C 系列 | 拍照、颜色与 OK/NG 检查 / Image capture and inspection | SCMVS |
| MCGS 触摸屏 / HMI | 配套操作、模拟瓶到位 / Operation and bottle-present simulation | 对应版本 MCGS / Compatible MCGS version |

机器人程序使用 **24 个取签位、4 个贴标位**。使用其他设备时，需要重新核对坐标和输入输出信号。

The robot program uses **24 pick slots and 4 placement positions**. Check coordinates and input/output signals when adapting the project to other equipment.

**接线参考 / Wiring reference:** [本项目 ABB 信号表](06-新手使用说明/本项目ABB信号表.docx)。其他项目必须按自己的信号表与实际接线修改程序。 / Other projects must adapt the program to their own signal table and wiring.

## 当前主程序 / Current main program

[打开带中文注释的完整程序 / Open the commented program](02-ABB机器人程序/MainModule.mod) · [改动和加载方法 / Changes and loading](02-ABB机器人程序/视觉通信说明.md)

当前主程序区分合格、NG 与通信故障，拍照前清空旧结果，并处理连接、接收超时。[MainModule.mod](02-ABB机器人程序/MainModule.mod) 就是当前主版本；旧程序仅保存在 [旧版备份](02-ABB机器人程序/旧版备份/README.md)，用于对照和回退。

The revised program distinguishes accepted labels, NG and communication faults, clears previous results before inspection, and handles connection and receive timeouts. [MainModule.mod](02-ABB机器人程序/MainModule.mod) is the current main version. The original program is retained only in [旧版备份](02-ABB机器人程序/旧版备份/README.md) for comparison and rollback.

下载和加载主目录中的 MainModule.mod；备份目录不是运行入口，不要同时加载其中的同名模块。改进版已通过电脑协议测试，我也已完成 RobotStudio 编译检查和实机运行验证（2026-12-10）。其他设备使用前仍需按说明核对并验证。

Download and load MainModule.mod from the main program directory. The backup is not an entry point; do not load its duplicate module alongside the main version. Computer protocol tests pass. I also completed the RobotStudio compilation check and physical robot run on 2026-12-10. Other cells still require their own checks and validation.

## 🚀 第一次使用 / First steps

1. **只想了解 / Just exploring:** 看视频，再读 [从哪里开始](06-新手使用说明/从哪里开始.md)。 / Watch the video, then read the getting-started guide.
2. **想看代码 / Reading code:** 从 [ABB 程序说明](02-ABB机器人程序/程序说明.md) 看 main 与 k0～k4、s 的关系。 / Start with the ABB routine guide.
3. **想打开工程 / Opening projects:** 在对应厂商软件中打开 PLC、HMI 与 SCMVS 文件；GitHub 不能直接显示梯形图和触摸屏画面。 / Use the vendor applications; GitHub does not render these native project formats.
4. **想接自己的设备 / Adapting to hardware:** 先核对 [信号对应表](06-新手使用说明/信号对应表.md)、网络、工具与坐标，再在对应软件检查和低速验证。 / Verify signals, networking, tooling and coordinates before software checks and low-speed validation.

## 程序文件与可选工具 / Programs and optional tools

02～05 文件夹包含这套设备使用的程序和配置。辅助调试工具用于在电脑上模拟相机通信，使用方法见该文件夹说明。

Folders 02–05 contain the programs and configuration for this cell. The optional tools simulate camera communication on a computer; see their folder for instructions.

## 反馈与使用范围 / Feedback and usage

[提问或反馈 / Ask a question](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/issues) · [参与贡献 / Contributing](参与贡献.md) · [使用范围与声明 / Usage and notices](使用范围与声明.md) · [更新记录 / Changelog](更新记录.md)

目前为公开技术展示，尚未指定通用开源许可证；厂商软件安装包、设备授权、论文和整机恢复备份不在仓库中。

This is a public technical showcase without a general open-source license at present. Vendor installers, device licenses, theses and full controller recovery backups are not included.
