# MCGS 触摸屏 / HMI

[4.MCE](4.MCE) · [配套 FX5U 工程 / PLC project](../03-PLC程序/README.md)

我在触摸屏上用 PLC 的内部位 `M300` 模拟瓶到位。联调时，瓶到位、相机判定和贴标完成这三项要分开看。

I use `M300` to simulate bottle presence on the HMI. The inspection result and placement feedback come from different devices.

| 现场要看什么 / Question | 到哪里看 / Where to check |
|---|---|
| 模拟瓶到位 / Simulated bottle presence | MCGS 按钮绑定和 PLC 的 `M300` / HMI binding and PLC bit |
| 标签检测结果 / Inspection result | ABB 示教器上 `s` 输出的四字节报文 / Four bytes printed by `s` on the pendant |
| 贴标是否完成 / Placement complete | ABB 的 `o9` 脉冲送到 FX5U 的 `X31` / ABB output `o9` to PLC input `X31` |

用兼容版本的 MCGS 打开工程，核对画面按钮、变量绑定和通信驱动。PLC 端的条件在 GX Works3 中查看。换设备时还要确认屏幕型号和通信参数。

Open the project in a compatible MCGS version to check buttons, bindings and the driver. Check PLC conditions in GX Works3. Confirm the HMI model and communication settings for your equipment.
