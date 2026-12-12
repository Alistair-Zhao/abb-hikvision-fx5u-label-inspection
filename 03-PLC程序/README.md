# 三菱 FX5U PLC / Mitsubishi FX5U

[4.gx3](4.gx3) · GX Works3 · [本项目 ABB 信号表（Word）](../06-使用说明/本项目ABB信号表.docx) · [程序信号对照 / I/O](../06-使用说明/信号对应表.md)

我用 FX5U 下发任务和目标颜色。ABB 通过网线直接读取相机结果，完成工序后给 PLC 发脉冲。

The FX5U requests a task and target color. ABB reads the camera over Ethernet and pulses the corresponding output after completing the operation.

| 工序 / Task | ABB 输入 / Input | RAPID | ABB 完成输出 / Completion |
|---|---|---|---|
| 取瓶放盒 / Load bottle | `i9` | `k0` | `o7` |
| 加盖 / Fit lid | `i10` | `k1` | `o8` |
| 蓝签 / Blue label | `i11` | `k2` → `k4` | 贴标后发 `o9` / `o9` after placement |
| 白签 / White label | `i12` | `k3` → `k4` | 贴标后发 `o9` / `o9` after placement |

[ABB 主程序](../02-ABB机器人程序/MainModule.mod)将完成输出置位，等待 0.5 秒后复位。**蓝签和白签共用 `o9`，错色或 NG 退回时不发这个脉冲。** 联调时要核对 PLC 如何结束请求，以及下一次取签由什么条件触发。

The robot waits 0.5 s before resetting each completion output. Both label tasks share `o9`. A return produces no pulse. Check how the PLC ends a request and starts the next pick.

表中是 ABB 逻辑信号名。核对 PLC 的 X/Y 地址时，请用 GX Works3 打开工程，对照梯形图、[EIO.cfg](../02-ABB机器人程序/EIO.cfg) 和现场接线。

Verify PLC addresses against the ladder logic in GX Works3, the ABB I/O configuration and the wiring.
