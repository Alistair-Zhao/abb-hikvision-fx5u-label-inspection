# ABB + 海康视觉 + FX5U 标签检测与贴装

**ABB RAPID · Hikrobot Vision · Mitsubishi FX5U · Label Inspection & Placement**

这是我参与搭建的瓶装产品装配工位。三菱 FX5U PLC 下发取瓶、加盖和贴标任务，ABB 机器人通过网线与海康智能相机进行 TCP Socket 通信。**标签颜色符合要求且检测合格才贴标，错色或 NG 就放回原来的料格。**

I helped build this bottle assembly cell. The FX5U requests a blue or white label. The ABB robot checks the camera result over Ethernet and either places the label or returns it to its original slot.

[ABB 主程序](02-ABB机器人程序/MainModule.mod) · [ABB 与 FX5U 的 I/O 信号表（Word）](06-使用说明/本项目ABB信号表.docx) · [使用指南](06-使用说明/使用指南.md) · [电脑模拟](辅助调试工具/README.md)

## ABB 原版程序运行视频（修改前）

[![ABB 原版程序运行实拍，左侧为机器人，右侧为相机和示教器](01-运行演示/运行预览.gif)](01-运行演示/整体运行视频.mp4)

[完整视频 / Full video · 21 s](01-运行演示/整体运行视频.mp4) · [画面说明](01-运行演示/README.md) · [视频中的原版程序](02-ABB机器人程序/旧版备份/MainModule.mod) · [两版区别](02-ABB机器人程序/旧版备份/README.md)

这段视频是我修改 ABB 程序前录的。后来我在[当前主程序](02-ABB机器人程序/MainModule.mod)里完善了报文校验和通信异常处理，取签、退回和贴标动作保持不变。

The video and GIF show the original ABB program. I later revised frame validation and communication error handling. The pick, return and placement motions are unchanged.

## 标签怎么判定 / Inspection logic

ABB 每次取一张标签，到拍照位 `p100` 后发小写 `k`。相机返回四个字节。**同一张合格白签，PLC 要白签时贴标，要蓝签时退回。**

ABB sends a lowercase `k` at the inspection position. The camera replies with four bytes. The requested color determines whether an accepted label is placed.

| 相机返回 / Reply | 结果 / Inspection | 要蓝签 `i11` / Blue | 要白签 `i12` / White |
|---|---|---|---|
| `b;1;` | 蓝签合格 / Blue OK | 贴标 / Place | 原位放回 / Return |
| `w;1;` | 白签合格 / White OK | 原位放回 / Return | 贴标 / Place |
| `b;0;`、`w;0;` | 检测不合格 / NG | 原位放回 / Return | 原位放回 / Return |

蓝白签共用 **24 个取签位、4 个贴标位**。每次调用 `k2` 或 `k3` 只检查一格。退回的标签不占贴标位，也不发完成脉冲 `o9`。当前程序收到未约定的四字节报文会停住，通信出错时清理连接并上报错误。

Both colors share 24 pick slots and four placement positions. A return uses no placement position and emits no `o9` pulse. The current program stops on unknown four-byte replies and reports socket errors after cleanup.

[工序与计数 / Routines](02-ABB机器人程序/程序说明.md) · [视觉通信 / Protocol](02-ABB机器人程序/视觉通信说明.md) · [常见问题 / FAQ](06-使用说明/常见问题.md)

## 工位连接 / System connections

```mermaid
flowchart TD
    H["MCGS 触摸屏"] <-->|"操作与状态"| P["三菱 FX5U PLC"]
    P -->|"任务与目标颜色 / I/O"| R["ABB 机器人"]
    R -->|"完成信号 / I/O"| P
    R -->|"网线 · TCP · 发送 k"| C["海康智能相机 · TCP Server"]
    C -->|"四字节检测结果"| R
```

[这套工位的 I/O 信号表（Word）](06-使用说明/本项目ABB信号表.docx)里，A 端是 ABB 机器人，B 端是 FX5U PLC。PLC 从 `Y` 点发任务，从 `X` 点接收机器人反馈。每道工序用到的地址和端子都列在[信号对应表](06-使用说明/信号对应表.md)里。

The [wiring sheet](06-使用说明/本项目ABB信号表.docx) lists ABB terminals on side A and FX5U addresses on side B. The PLC sends requests through `Y` outputs and receives feedback through `X` inputs. See the [I/O guide](06-使用说明/信号对应表.md) for each task.

## 工程文件 / Project files

| 设备 / Component | 工程 / Files | 软件 / Software |
|---|---|---|
| [ABB 机器人 / Robot](02-ABB机器人程序/README.md) | [MainModule.mod](02-ABB机器人程序/MainModule.mod) · [user.sys](02-ABB机器人程序/user.sys) · [EIO.cfg](02-ABB机器人程序/EIO.cfg) | RobotStudio |
| [三菱 FX5U / PLC](03-PLC程序/README.md) | [4.gx3](03-PLC程序/4.gx3) | GX Works3 |
| [MCGS 触摸屏 / HMI](04-触摸屏程序/README.md) | [4.MCE](04-触摸屏程序/4.MCE) | MCGS |
| [海康智能相机 / Camera](05-海康相机方案/README.md) | [kkk.scsln](05-海康相机方案/kkk.scsln) · [相机设置](05-海康相机方案/设置说明.md) | SCMVS |

## 没有设备怎么试 / Try without hardware

[![Protocol tests](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml/badge.svg)](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml)

现场运行不依赖 Python。只有电脑时，可以用 Python 3.11 及以上版本检查报文收发，无需安装第三方库。下面的命令运行通信测试，[模拟器说明](辅助调试工具/README.md)里有收发示例和预期输出。

Python is optional. Use Python 3.11+ to run the protocol tests or follow the [simulator guide](辅助调试工具/README.md) to exchange sample frames locally.

```bash
git clone https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection.git
cd abb-hikvision-fx5u-label-inspection
cd 辅助调试工具
python -m unittest discover -s tests -v
```

## 当前主程序验证 / Current version

我在 **2026-12-10** 用 RobotStudio 检查了当前主程序，并在原工位实机运行通过。上面的自动测试只检查 Python 通信工具。换设备前请先看[移植与验证](06-使用说明/移植与验证.md)，逐项核对坐标、工具、接线、相机参数和设备联锁。原版与当前版不能同时加载。

I compiled the current main program in RobotStudio and ran it on the original cell on **2026-12-10**. Automated tests cover only the Python tools. Review the [porting checklist](06-使用说明/移植与验证.md) before adapting the project. Load only one version of the robot module.

## 反馈与使用范围 / Feedback and permissions

[提问与反馈](参与贡献.md) · [提交修改](CONTRIBUTING.md) · [后续改进](ROADMAP.md) · [更新记录](更新记录.md) · [使用范围](使用范围与声明.md)

本项目源码公开，采用[自定义非商业使用许可](LICENSE)。允许按许可进行非商业学习、研究、修改及免费分享。商业用途请先通过 [GitHub Issues](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/issues) 联系我，并取得相关著作权人的明确书面授权。仓库不含厂商安装包、控制器授权或整机恢复备份。该许可限制商用，不属于 OSI 定义的开源许可。

Source available under a [custom noncommercial license](LICENSE). Noncommercial study, research, modification and free redistribution are permitted under its terms. Commercial use requires prior written permission from the relevant rights holders. Contact me through GitHub Issues. Vendor installers, controller licenses and full recovery backups are excluded. The license is not OSI-approved.
