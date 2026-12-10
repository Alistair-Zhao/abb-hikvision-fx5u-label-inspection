# 可选调试工具 / Optional development tools

我把相机通信模拟器、协议测试和独立 RAPID 通信示例放在这个目录，方便没有设备时检查报文收发。设备正常运行不依赖这些工具。

These tools simulate camera communication, test the protocol and provide a standalone RAPID example. They are optional and are not required to run the cell.

| 路径 / Path | 用途 / Purpose |
|---|---|
| tools/mock_camera.py | 电脑模拟相机，发预设结果，不识别图像 / Sends preset responses, no image recognition |
| tools/protocol.py | 电脑模拟客户端，发 k 并解析四字节结果 / Client for trigger and result parsing |
| tools/__init__.py | Python 包标记 / Python package marker |
| tests/ | 检查四种结果、分段接收、断线、超时等 / Protocol and socket test cases |
| 独立通信示例/CameraComm.mod | 另一个无运动 RAPID 示例；不是现场 MainModule / Separate motion-free example, not the current main module |

## 电脑测试 / Desktop tests

仅使用本目录时需要 Python 3.11+，无第三方依赖。先在终端进入本目录，再执行：

Python 3.11+ is needed only for these tools, with no third-party dependencies. Change the terminal directory to this folder first:

```bash
python -m unittest discover -s tests -v
```

启动模拟相机 / Start the mock camera:

```bash
python -m tools.mock_camera --host 127.0.0.1 --port 8192 --responses "b;1;,w;1;,b;0;,w;0;"
```

另一个终端进入同一目录 / In another terminal in the same directory:

```bash
python -m tools.protocol --host 127.0.0.1 --port 8192
```

127.0.0.1 只连接本机，不是实际相机的地址。模拟器不控制机器人，也不证明实际图像识别效果。

127.0.0.1 means this computer, not the physical camera. The simulator does not control the robot or validate real image recognition.

## RAPID 示例与机器人程序不同 / The optional RAPID example differs

主程序 s 和独立 CameraCheck 都只将明确 b;0;/w;0; 转为 n，连接与接收分别限时 2 秒。区别在于错误处理：主程序遇到非法报文会停住，通信错误清理后上报；独立示例返回 e，由调用方决定后续处理。示例不移动机器人或操作吸盘，不能直接替换 s 后运行。主程序已在我的设备上通过编译和运行；独立示例还需要在目标控制器上编译和测试。

Both the main s and the standalone CameraCheck map only explicit b;0;/w;0; to n, with separate two-second connect and receive timeouts. Their error handling differs: the main program stops on undefined frames and propagates communication errors after cleanup; the example returns e for the caller to handle. The example contains no motion or suction control and is not a drop-in replacement for s. I have compiled and run the main program on my robot. The standalone example still needs to be compiled and tested on its target controller.
