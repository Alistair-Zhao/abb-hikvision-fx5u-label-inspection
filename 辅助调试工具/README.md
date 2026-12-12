# 标签检测与贴装模拟

[下载 ABB-Label-Demo.zip](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/raw/refs/heads/main/%E8%BE%85%E5%8A%A9%E8%B0%83%E8%AF%95%E5%B7%A5%E5%85%B7/ABB-Label-Demo.zip) · [工位程序](../02-ABB机器人程序/MainModule.mod) · [I/O 信号对照](../06-使用说明/信号对应表.md)

我把当前 ABB 程序里的取签、拍照、判断和退签流程做成了离线演示。解压后双击 **`ABB-Label-Demo.html`**，用浏览器打开即可。演示不会连接现场设备。

## 让相机连续两次返回白签合格

1. 选“蓝签”和“白签合格”，点“运行一次”。收到 `w;1;`，颜色不符，标签放回第 1 格，`X31` 没有脉冲。
2. 保留“白签合格”，把 PLC 请求改成“白签”，再运行一次。机器人从第 2 格取签，贴到第 1 个位置，`X31` 出现 0.5 秒脉冲。

换成蓝签或白签 NG，可以看到取签计数前进，贴标计数不变。选“报文错误”或“接收超时”时，演示停在拍照位。点“重置”清空本次模拟记录。

演示根据选定的结果判定，画面和动作时长仅为示意。图像识别、机械路径和实机故障恢复需要在对应设备上验证。

## 本机 TCP 测试（可选）

[![Protocol tests](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml/badge.svg)](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/actions/workflows/tests.yml)

想看实际的 Socket 收发时，再用压缩包里的 `TCP` 目录。用 Python 3.11 或以上版本在解压目录运行下面一条命令，无需安装第三方库。

```bash
python TCP/check.py
```

它在本机启动模拟相机，客户端依次建立四次连接，各发送一次小写 `k`，校验完自动关闭服务。正常输出包含这四行。

```text
k -> b;1; -> b
k -> w;1; -> w
k -> b;0; -> n
k -> w;0; -> n
```

## 想改报文或排查通信时

- [模拟相机](tools/mock_camera.py)按设定顺序返回结果，支持延迟和分段发送。
- [客户端](tools/protocol.py)发触发字符，收满四字节后解析。只有明确的 NG 报文才解析成 `n`。
- 在本目录运行 `python -m unittest discover -s tests -v`，可检查[协议和连接测试](tests/)。自动测试仅覆盖这些电脑工具。
- [独立 RAPID 示例](独立通信示例/CameraComm.mod)不带运动或吸盘操作。`CameraCheck` 遇到异常返回 `e`。现场[主程序](../02-ABB机器人程序/视觉通信说明.md)在非法报文时停住，通信错误则清理后上报。两段程序的异常处理不同，独立示例还需在目标控制器上验证。

## Offline demo

[Download the ZIP](https://github.com/Alistair-Zhao/abb-hikvision-fx5u-label-inspection/raw/refs/heads/main/%E8%BE%85%E5%8A%A9%E8%B0%83%E8%AF%95%E5%B7%A5%E5%85%B7/ABB-Label-Demo.zip), extract it and open `ABB-Label-Demo.html` in a browser. Choose a blue request and a passing white label, then switch the request to white. Watch the slot counter and the `X31` pulse. The browser simulates the decision logic offline.

For a real local TCP exchange, run `python TCP/check.py` from the extracted folder with Python 3.11+. Only this optional check requires Python.
