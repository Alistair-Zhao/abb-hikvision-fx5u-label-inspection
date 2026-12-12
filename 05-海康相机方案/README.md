# 海康智能相机 / Hikrobot SCMVS

[kkk.scsln](kkk.scsln) · [触发和输出设置 / Setup](设置说明.md) · [ABB 通信程序 / Robot code](../02-ABB机器人程序/MainModule.mod)

我用网线连接 ABB 和海康智能相机。ABB 到拍照位后建立 TCP 连接，发一个小写 `k`。相机返回颜色和合格标志，原始得分留在相机端。

The ABB robot connects to the camera over Ethernet and sends a lowercase `k` at the inspection position. The reply carries the color and a pass/fail flag. The numeric score stays on the camera.

**相机显示 OK，为什么还会退回？**

例如相机发回 `w;1;`，表示白签合格。PLC 要白签就贴标，要蓝签就放回原位。两种情况下，相机给的结果完全相同。

**Why can an OK label go back?** A `w;1;` reply means an accepted white label. ABB places it for a white request and returns it for a blue request.

用 SCMVS 打开方案后，先看通信触发和结果输出，再对照自己的光源、镜头和标签样本检查检测区域与阈值。

Open the solution in SCMVS to check the trigger and result output, then review the inspection region and threshold for your lighting, lens and samples.
