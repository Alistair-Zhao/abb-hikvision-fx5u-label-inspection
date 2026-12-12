# ABB 原版程序运行视频（修改前）

我录这段视频时还没改 ABB 机器人程序。右下角示教器显示的是[原版 MainModule.mod](../02-ABB机器人程序/旧版备份/MainModule.mod)。

I recorded this run before modifying the ABB robot program. Both the video and the GIF show the original version.

[![ABB 原版程序运行预览](运行预览.gif)](整体运行视频.mp4)

[完整视频 / Full video](整体运行视频.mp4) · 21 秒 · MP4 / HEVC · [Alistair-Zhao 整理发布](../README.md)

左边是机器人，右上是海康相机的检测画面，右下是 ABB 示教器。示教器里能看到 `b;1;`（蓝签合格）、`w;1;`（白签合格）和 `b;0;`（蓝签 NG）。是否贴标还要看 PLC 当时要哪种颜色。

The robot is on the left, the camera view is at the top right and the ABB pendant is at the bottom right. The pendant shows the inspection result. Placement also depends on the color requested by the PLC.

## 视频里的程序 / Code in the recording

约第 2 秒能看到原版的 `s` 例程。后来我在[当前主程序](../02-ABB机器人程序/MainModule.mod)里加了报文校验、连接和接收超时处理。具体改动见[两版对照](../02-ABB机器人程序/旧版备份/README.md)。

The original `s` routine appears around 0:02. The [current version](../02-ABB机器人程序/MainModule.mod) adds stricter frame validation and explicit timeouts. See the [comparison](../02-ABB机器人程序/旧版备份/README.md).

网页无法播放时，下载 MP4 后用支持 HEVC 的播放器打开。 / If playback fails, download the MP4 and use an HEVC-compatible player.
