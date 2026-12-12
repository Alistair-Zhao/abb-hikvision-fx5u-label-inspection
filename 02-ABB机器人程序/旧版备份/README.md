# ABB 原版程序 / Original ABB program

[工位运行视频](../../01-运行演示/README.md)录制时用的就是这里的 [MainModule.mod](MainModule.mod)。我保留了这份原版，方便对着示教器画面看代码。原版和当前版的模块都叫 `MainModule`，请勿同时加载。

The [recording](../../01-运行演示/README.md) shows this original [MainModule.mod](MainModule.mod). Both versions are named `MainModule`. Load only one at a time.

| 情况 / Case | 原版 / Original | [当前主程序](../MainModule.mod) / Current |
|---|---|---|
| `b;1;`、`w;1;` | 返回 `b` 或 `w` / Accepted color | 相同 / Same |
| `b;0;`、`w;0;` | 返回 `n` / NG | 相同 / Same |
| 其他四字节，如 `b;2;` / Unknown four-byte frame | 也返回 `n` / Also treated as NG | 提示 `Camera data error` 并停住 / Stops with a data error |
| 连接、接收 / Connect, receive | 未单独设置超时 / No explicit timeout | 各 2 秒 / Two seconds each |
| 通信错误 / Socket error | 无专门清理例程 / No dedicated cleanup | 清空结果，尝试关闭连接并上报原错误 / Clears the result, attempts to close and rethrows |

取签位置、贴标位置、运动指令和完成脉冲保持不变。详见[视觉通信说明](../视觉通信说明.md)。

Pick and placement targets, motion instructions and completion pulses are unchanged. See the [communication guide](../视觉通信说明.md).
