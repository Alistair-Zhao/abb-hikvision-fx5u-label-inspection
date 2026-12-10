<div align="center">

# ABB + 海康视觉：标签检测与自动贴装
### ABB + Hikrobot Vision: Label Inspection & Placement

**PLC 下任务，机器人取标签，相机检查颜色；合格贴上，不合格放回原位。**

**The PLC requests a label color. The robot picks a label, the camera checks it, and the robot either places it or returns it to its original slot.**

[看运行视频 / Demo](01-运行演示/整体运行视频.mp4) · [新手从这里开始 / Start here](06-新手使用说明/从哪里开始.md) · [原程序 / Original programs](02-ABB机器人程序/) · [常见问题 / FAQ](06-新手使用说明/常见问题.md)

[![Optional protocol tests](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml/badge.svg)](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml)

</div>

## 🎬 先看效果 / See it in action

[![设备实际运行预览 / Real equipment preview](01-运行演示/运行预览.gif)](01-运行演示/整体运行视频.mp4)

**[打开完整原视频 / Open the full original video](01-运行演示/整体运行视频.mp4)** · 约 21 秒 / approximately 21 seconds

上方是原视频生成的无声动图预览；完整 MP4 原文件保持不变。不能播放时可下载后用支持 HEVC 的播放器打开。

The GIF is a silent preview made from the video. The original MP4 is unchanged; download it and use an HEVC-capable player if browser playback is unavailable.

## 这套设备做什么？ / What does it do?

完成瓶子装盒、加盖和标签贴装。PLC 指定蓝签或白签，ABB 吸取后送到固定拍照位置；海康相机检查颜色及合格状态。**颜色正确且合格就贴标，错色或 NG 就放回刚才的取料位置。**

The cell loads bottles into boxes, fits lids and applies labels. The PLC selects blue or white. The ABB robot presents the picked label to a fixed camera position. **A matching, accepted label is placed; a wrong-color or NG label is returned to the same pick slot.**

```mermaid
flowchart LR
    A[PLC 指定颜色 / Select color] --> B[ABB 吸取标签 / Pick label]
    B --> C[海康相机检查 / Camera inspection]
    C --> D{颜色正确且合格? / Match and OK?}
    D -->|是 / Yes| E[贴到产品上 / Place on product]
    D -->|错色或 NG / Wrong color or NG| F[原位放回 / Return to pick slot]
```

这是固定料位与固定拍照姿态的集成项目，不是视觉定位抓取或强化学习项目。现场设备运行**不需要 Python**。

This is a fixed-slot, fixed-camera-pose integration project, not vision-guided localization or reinforcement learning. **Python is not required to operate the cell.**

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

每个目录里的 README.md 都是该目录的说明首页。中文目录供直观查找；英文解释与原程序文件名便于全球读者使用。

Each directory has its own README.md explaining the files. Folder names are Chinese, while the guides are bilingual and original program filenames are preserved.

## 🧩 设备与软件 / Hardware and software

| 设备 / Component | 负责什么 / Role | 打开工程的软件 / Software |
|---|---|---|
| 三菱 Mitsubishi FX5U | 安排工序、指定目标颜色 / Sequence and target color | GX Works3 |
| ABB 机器人 / Robot | 取瓶、加盖、取签、放回、贴标 / Handling and placement | RobotStudio / ABB controller |
| 海康 Hikrobot MV-SC3016C 系列 | 拍照、颜色与 OK/NG 检查 / Image capture and inspection | SCMVS |
| MCGS 触摸屏 / HMI | 配套操作、模拟瓶到位 / Operation and bottle-present simulation | 对应版本 MCGS / Compatible MCGS version |

原程序使用 **24 个取签位、4 个贴标位**。具体坐标和 I/O 属于原工位；文件不是控制柜完整恢复备份。

The original program uses **24 pick slots and 4 placement positions**. Coordinates and I/O are specific to the original cell; the files are not a complete controller recovery backup.

**接线参考 / Wiring reference:** [本项目 ABB 信号表](06-新手使用说明/本项目ABB信号表.docx)。其他项目必须按自己的信号表与实际接线修改程序。 / Other projects must adapt the program to their own signal table and wiring.

## 🚀 第一次使用 / First steps

1. **只想了解 / Just exploring:** 看视频，再读 [从哪里开始](06-新手使用说明/从哪里开始.md)。 / Watch the video, then read the getting-started guide.
2. **想看代码 / Reading code:** 从 [ABB 程序说明](02-ABB机器人程序/程序说明.md) 看 main 与 k0～k4、s 的关系。 / Start with the ABB routine guide.
3. **想打开工程 / Opening projects:** 在对应厂商软件中打开 PLC、HMI 与 SCMVS 文件；GitHub 不能直接显示梯形图和触摸屏画面。 / Use the vendor applications; GitHub does not render these native project formats.
4. **想接自己的设备 / Adapting to hardware:** 先核对 [信号对应表](06-新手使用说明/信号对应表.md)、网络、工具与坐标，再在对应软件检查和低速验证。 / Verify signals, networking, tooling and coordinates before software checks and low-speed validation.

## 原程序与辅助示例 / Originals versus optional examples

**02～05 目录是作者确认的原工程，本次只整理目录与说明，没有改动原程序。** 文件校验见 [原文件校验值](06-新手使用说明/原文件校验值.sha256)。

**Directories 02–05 contain the author-confirmed original projects. This update changes organization and documentation only.** File checksums are provided for verification.

辅助目录的独立 RAPID 示例和 Python 测试是后补的调试材料，不替代原工程。测试徽章仅表示辅助通信测试结果，不代表机器人编译、视觉准确率或实机认证。

The separate RAPID example and Python tests are supplementary materials, not replacements for the original projects. The badge reports optional protocol tests only, not robot compilation, vision accuracy or hardware certification.

## 反馈与使用范围 / Feedback and usage

[提问或反馈 / Ask a question](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/issues) · [参与贡献 / Contributing](参与贡献.md) · [使用范围与声明 / Usage and notices](使用范围与声明.md) · [更新记录 / Changelog](更新记录.md)

目前为公开技术展示，尚未指定通用开源许可证；厂商软件安装包、设备授权、论文和整机恢复备份不在仓库中。

This is a public technical showcase without a general open-source license at present. Vendor installers, device licenses, theses and full controller recovery backups are not included.
