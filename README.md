# ABB + 海康视觉 + FX5U 标签检测与贴装

[![Protocol tests](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml/badge.svg)](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml)
![Platform](https://img.shields.io/badge/Platform-ABB%20%2B%20Hikrobot%20%2B%20FX5U-darkgreen)

**面向实际产线的视觉辅助标签检测与贴装技术方案。** 三菱 FX5U 负责工序与目标颜色，ABB 机器人吸取标签并触发海康智能相机，根据颜色及 OK/NG 状态选择贴装或原位退回。

Production-oriented integration of an ABB robot, a Hikrobot smart camera and a Mitsubishi FX5U PLC for label inspection and placement.

本项目包含作者确认的 **ABB 现场主程序、FX5U PLC 工程、MCGS 触摸屏工程及海康 SCMVS 相机方案**。实际设备使用 ABB RAPID、PLC 与相机方案完成任务，**不依赖 Python**。

## 整体运行视频

[观看或下载整体运行演示视频](demo-overall-operation.mp4)

作者提供的设备总体运行实拍，原文件名为 12月10日.mp4。视频按原文件上传，未剪辑；它展示现场运行，不替代逐项测试记录。

## 先看这里：实际工程代码

| 现场文件 | 用途 |
|---|---|
| [site-project/MainModule.mod](site-project/MainModule.mod) | ABB 完整活动主模块：main、k0～k4、s、24 个取签点与 4 个贴标点 |
| [site-project/user.sys](site-project/user.sys) | ABB reg1～reg5 等数据声明 |
| [site-project/EIO.cfg](site-project/EIO.cfg) | ABB 现场 I/O 配置 |
| [site-project/4.gx3](site-project/4.gx3) | 三菱 FX5U 的 GX Works3 原工程 |
| [site-project/4.MCE](site-project/4.MCE) | MCGS 触摸屏原工程 |
| [site-project/kkk.scsln](site-project/kkk.scsln) | 海康 SCMVS 原相机方案 |

来源、打开方式、程序对应关系与校验值见 [现场工程说明](site-project/README.md)。这些原文件由作者于 2026-12-09 确认，发布时保持内容不变；不包含控制柜整机恢复备份或软件授权。

仓库另附独立通信示例和电脑模拟测试工具，方便技术交流；它们不替代现场原工程。

## 工作流程

```mermaid
flowchart TD
    A[FX5U 给定目标颜色] --> B[ABB 从当前料位吸取]
    B --> C[到达固定拍照姿态]
    C --> D[通过 TCP 发送小写 k]
    D --> E[相机返回颜色与 OK/NG]
    E --> F{颜色匹配且 OK?}
    F -->|是| G[在产品目标位置贴装]
    F -->|错色或明确 NG| H[返回本次取料位置并释放]
    E -->|通信失败或非法报文| I[返回独立通信异常状态 e]
    H --> J[结束本次取签，由任务控制决定下一次请求]
```

## 已验证的现场流程

- PLC 下发蓝签或白签任务，机器人执行对应工序。
- 一个料盘共 **24 个取签位置**，蓝白标签可以混放；**4 个贴标位置**。
- 合格且颜色匹配时贴标；错色、低得分 NG 时返回本次取料位置。
- 设置空位模拟空吸，验证该成像条件下的 NG 返回流程。
- 光照变化引起的识别波动，通过调整成像条件、阈值及重新标定处理；气动吸取问题通过气路与供气调整处理。

以上为项目现场流程记录。当前仓库的独立通信模块经过重新整理，**尚未在 RobotStudio / RobotWare 中编译或重新进行实机验证**；Python 测试只验证协议及模拟服务器，不证明机器人路径或实际视觉性能。公开版本不提供逐次现场测试数据，也不宣称跨产线通用成功率。

## 通信约定

| 项目 | 约定 |
|---|---|
| ABB 角色 | TCP 客户端 |
| 相机角色 | TCP Server |
| 示例地址 | `192.168.3.66:8192`，按现场网络修改 |
| 拍照触发 | 小写 ASCII `k`，1 字节 |
| 合格蓝色 | `b;1;` |
| 合格白色 | `w;1;` |
| 蓝色 NG | `b;0;` |
| 白色 NG | `w;0;` |

返回主体固定为 **4 个 ASCII 字节**。`1`、`0` 是在相机结果输出中明确映射的 OK / NG 字符，不是对任意软件数值状态码的假定。相机必须在 NG 时也输出完整结果。完整说明见 [通信与相机配置](docs/camera-setup.md)。

## 文件导航

| 文件 | 内容 |
|---|---|
| [rapid/CameraComm.mod](rapid/CameraComm.mod) | 无运动指令的 RAPID 通信模块；返回 `b`、`w`、`n` 或 `e` |
| [docs/integration.md](docs/integration.md) | 与取料、原位退回及任务流程的集成方法 |
| [docs/io-map.md](docs/io-map.md) | 机器人和 PLC 接口、吸盘及计数说明 |
| [docs/camera-setup.md](docs/camera-setup.md) | SCMVS 触发、结果字段和调试步骤 |
| [docs/production-notes.md](docs/production-notes.md) | 产线应用范围、版本差异和现场调试经验 |
| [tools/mock_camera.py](tools/mock_camera.py) | TCP 相机模拟器，不执行图像识别 |
| [tests](tests) | 标准库单元测试和本机 Socket 集成测试 |
| [docs/validation.md](docs/validation.md) | 测试项目、执行方式及验证范围 |
| [CHANGELOG.md](CHANGELOG.md) | 版本更新记录 |

## 可选：在电脑上模拟验证协议（现场运行不需要）

只有使用以下可选模拟器及自动测试时，才需要 Python 3.11 或更新版本；无第三方依赖。GitHub 的 Protocol tests 徽章仅代表辅助 Python 测试结果。

```bash
python -m unittest discover -s tests -v
```

启动模拟相机：

```bash
python -m tools.mock_camera --host 127.0.0.1 --port 8192 --responses "b;1;,w;1;,b;0;,w;0;"
```

另一个终端发起请求：

```bash
python -m tools.protocol --host 127.0.0.1 --port 8192
```

每个连接只完成一次 `k → 四字节结果` 交互。服务器依次循环返回设置的结果。要让机器人连接电脑上的模拟器，需要将监听地址和机器人模块中的 `camHost` 改为实际电脑有线地址。

## 独立通信示例的接入方式

1. 核实控制器具备本项目所用 Socket 指令及相应网络配置。
2. 修改模块内的 `camHost`、`camPort`、`camTimeout`，在对应版本的 RobotStudio / 控制器检查编译。
3. 先单独检查 `CameraCheck result;` 的返回值，再接入取签流程。
4. 按 [集成说明](docs/integration.md) 使用当前料位返回，配置运动点、工具数据及实际执行器输出。

示例的网络超时、严格报文检查和独立异常状态与原现场精简程序有区别。不要将仓库模块直接覆盖到原运动模块后自动运行。

## 资料来源与许可

协议与工艺来自本项目的 ABB / 海康相机 / FX5U 联调实践。公开代码和说明为独立整理的技术示例，未复制第三方驱动项目。相机颜色分类使用 SCMVS 内置工具，本项目没有实现新的颜色识别算法。

目前是**公开展示版本，尚未授予通用开源使用许可**。具体范围见 [NOTICE.md](NOTICE.md)。厂商软件、说明书、设备授权文件、整机备份及个人论文不在仓库内。

反馈问题时，请提供软件版本、去除敏感信息的原始报文和复现步骤，不要上传账号密码或未经处理的整机备份。

贡献流程见 [CONTRIBUTING.md](CONTRIBUTING.md)，问题报告请使用仓库的Issue模板。
