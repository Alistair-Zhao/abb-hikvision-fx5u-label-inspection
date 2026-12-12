# 可选调试工具 / Optional development tools

我把相机通信模拟器、协议测试和独立 RAPID 通信示例放在这个目录，方便没有设备时检查报文收发。设备正常运行不依赖这些工具。

These tools simulate camera communication, test the protocol and provide a standalone RAPID example. They are optional and are not required to run the cell.

| 路径 / Path | 用途 / Purpose |
|---|---|
| [tools/mock_camera.py](tools/mock_camera.py) | 电脑模拟相机，发预设结果，不识别图像 / Sends preset responses, no image recognition |
| [tools/protocol.py](tools/protocol.py) | 电脑模拟客户端，发 k 并解析四字节结果 / Client for trigger and result parsing |
| [tests/](tests/) | 检查四种结果、分段接收、断线、超时等 / Protocol and socket test cases |
| [CameraComm.mod](独立通信示例/CameraComm.mod) | 另一个无运动 RAPID 示例；不是现场 MainModule / Separate motion-free example, not the current main module |

## 电脑测试 / Desktop tests

仅使用本目录时需要 Python 3.11+，无第三方依赖。先在终端进入本目录，再执行：

Python 3.11+ is needed only for these tools, with no third-party dependencies. Change the terminal directory to this folder first:

```bash
python -m unittest discover -s tests -v
```

下面两个终端都使用本机测试端口 `18192`。先启动模拟相机。 / Both terminals use local test port `18192`. Start the simulator first.

```bash
python -m tools.mock_camera --host 127.0.0.1 --port 18192 --responses "b;1;,w;1;,b;0;,w;0;"
```

另开一个终端，进入同一目录运行客户端。 / Run the client from the same folder in another terminal.

```bash
python -m tools.protocol --host 127.0.0.1 --port 18192
```

客户端一次只发一个 `k`，收到结果后退出。保持第一个终端运行，在第二个终端连续执行上面的命令四次，应当依次看到下面四行。第五次从蓝签合格开始循环。

Run the client command four times with the same server running. Each call sends one `k` and exits. The fifth call starts the sequence again.

```text
frame='b;1;', result='b'
frame='w;1;', result='w'
frame='b;0;', result='n'
frame='w;0;', result='n'
```

`n` 表示相机明确返回 NG。客户端只解析报文，贴标与否还要由 [ABB 主程序](../02-ABB机器人程序/程序说明.md)对照 PLC 的请求判断。测试结束后在第一个终端按 `Ctrl+C`。

Only an explicit NG result maps to `n`. The robot also checks the requested color before placement. Press `Ctrl+C` in the first terminal to stop the simulator.

`127.0.0.1` 只连接本机。模拟器不控制机器人，也不验证图像识别效果。

127.0.0.1 means this computer, not the physical camera. The simulator does not control the robot or validate real image recognition.

## RAPID 示例与机器人程序不同 / The optional RAPID example differs

主程序 s 和独立 CameraCheck 都只将明确 b;0;/w;0; 转为 n，连接与接收分别限时 2 秒。区别在于错误处理：主程序遇到非法报文会停住，通信错误清理后上报；独立示例返回 e，由调用方决定后续处理。示例不移动机器人或操作吸盘，不能直接替换 s 后运行。主程序已在我的设备上通过编译和运行；独立示例还需要在目标控制器上编译和测试。

Both the main s and the standalone CameraCheck map only explicit b;0;/w;0; to n, with separate two-second connect and receive timeouts. Their error handling differs: the main program stops on undefined frames and propagates communication errors after cleanup; the example returns e for the caller to handle. The example contains no motion or suction control and is not a drop-in replacement for s. I have compiled and run the main program on my robot. The standalone example still needs to be compiled and tested on its target controller.
