# 三菱 FX5U PLC / Mitsubishi FX5U

[4.gx3](4.gx3) · GX Works3 · [本项目 I/O 信号表（Word）](../06-使用说明/本项目ABB信号表.docx) · [端子与程序信号对照](../06-使用说明/信号对应表.md)

我把 ABB 和 FX5U 的 I/O 放在同一张表里。**A 端是 ABB 机器人，B 端是三菱 FX5U PLC。** B 端的 `Y` 是 PLC 输出，给机器人发任务。B 端的 `X` 是 PLC 输入，接收机器人反馈。

The wiring sheet covers both devices. Side A is the ABB robot and side B is the FX5U PLC. PLC outputs (`Y`) send requests to ABB. PLC inputs (`X`) receive feedback from ABB.

## 任务与完成信号 / Requests and feedback

| 工序 / Task | FX5U 输出 → ABB 输入 | RAPID | ABB 完成输出 → FX5U 输入 |
|---|---|---|---|
| 取瓶放盒 / Load bottle | `Y31 → i9` | `k0` | `o7 → X27` |
| 加盖 / Fit lid | `Y32 → i10` | `k1` | `o8 → X30` |
| 蓝签 / Blue label | `Y33 → i11` | `k2`，合格贴标时调用 `k4` | `o9 → X31` |
| 白签 / White label | `Y34 → i12` | `k3`，合格贴标时调用 `k4` | `o9 → X31` |

以蓝签为例，PLC 用 `Y33` 发出请求，ABB 的 `i11` 收到信号后执行 `k2`。ABB 通过网线读取相机结果。收到 `b;1;` 就调用 `k4` 贴标，贴完后由 `o9` 给 PLC 的 `X31` 发完成脉冲。

**蓝签和白签共用 `X31`。** 错色或 NG 时，机器人把标签放回原格，PLC 收不到这次贴标完成脉冲。三路完成输出在 [ABB 主程序](../02-ABB机器人程序/MainModule.mod)中都是置位后等待 0.5 秒再复位。

For a blue request, `Y33` drives `i11` and ABB runs `k2`. A `b;1;` reply triggers placement in `k4`. Both colors share `o9 → X31`. A wrong-color or NG return produces no placement pulse. Each completion output resets after a 0.5 s wait.

在 GX Works3 里查梯形图时用表中的 `X`、`Y` 地址。在 RobotStudio 里查机器人信号时用 [EIO.cfg](../02-ABB机器人程序/EIO.cfg) 中的 `i`、`o` 名称。

Use the `X` and `Y` addresses in GX Works3 and the `i` and `o` names in RobotStudio.
