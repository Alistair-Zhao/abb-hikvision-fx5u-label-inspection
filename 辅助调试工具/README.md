# 可选调试工具 / Optional development tools

**初学者可以跳过。本目录不是设备运行必需项。 / Beginners can skip this directory. It is not required to run the cell.**

| 路径 / Path | 用途 / Purpose |
|---|---|
| tools/mock_camera.py | 电脑模拟相机，发预设结果，不识别图像 / Sends preset responses, no image recognition |
| tools/protocol.py | 电脑模拟客户端，发 k 并解析四字节结果 / Client for trigger and result parsing |
| tools/__init__.py | Python 包标记 / Python package marker |
| tests/ | 检查四种结果、分段接收、断线、超时等 / Protocol and socket test cases |
| 独立通信示例/CameraComm.mod | 另一个无运动 RAPID 示例；不是现场 MainModule / Separate motion-free example, not the original main module |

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

## RAPID 示例与原程序不同 / The optional RAPID example differs

原 s 将非合格返回统一转 n；独立 CameraCheck 只将明确 b;0;/w;0; 转 n，非法数据和通信失败返回 e，并设置 2 秒超时。它不移动机器人或操作吸盘。若采用示例，调用方必须另外处理 e，不能直接替换原 s 后运行。此示例未重新在控制器编译或实机验证。

The original s maps nonaccepted received frames to n. The separate CameraCheck maps explicit b;0;/w;0; to n and returns e for invalid data or communication failure, with a two-second timeout. It contains no motion or suction control. Callers must handle e explicitly; do not replace s blindly. This example has not been newly compiled or hardware-tested.
