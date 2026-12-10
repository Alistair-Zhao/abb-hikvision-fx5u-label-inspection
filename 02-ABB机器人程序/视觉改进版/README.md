# 视觉通信改进版 / Revised vision communication

本版保留现场程序的所有点位、运动、吸盘等待时间和 PLC 完成信号，只改进视觉通信，并在 k2、k3 和 s 中加入中文注释。原现场版本仍保存在上一级目录。

This revision preserves every taught target, motion, vacuum delay and PLC completion signal. It improves vision communication and adds Chinese comments in k2, k3 and s. The original field version remains in the parent directory.

## 改了什么 / Changes

| 情况 / Condition | 处理 / Behavior |
|---|---|
| `b;1;` | 返回 b：蓝签请求贴标，白签请求原位放回。 / Return b: accept for blue, return for white. |
| `w;1;` | 返回 w：白签请求贴标，蓝签请求原位放回。 / Return w: accept for white, return for blue. |
| `b;0;`、`w;0;` | 返回 n：得分不合格，按原流程放回本次取签位置。 / Return n: NG, return to the current pick slot. |
| 非约定四字节报文 / Undefined four-byte frame | 显示数据异常并停住，继续键不会跳过判断。 / Display an error and remain stopped; Continue cannot bypass it. |
| 连接或接收超时、断线 / Connect or receive timeout, disconnect | 清空结果、清理连接并上报原始错误；不按坏签放回。 / Clear the result, clean up and propagate the original error; do not treat it as material NG. |

连接与接收分别设置 2 秒等待上限，不代表整个 s 在 2 秒内必定结束。发送保持 ABB 默认行为。清理连接产生的错误不会覆盖最初的通信故障。每次拍照仍建立一次连接，不自动重拍，避免重复触发。

Connect and receive each have a two-second timeout; this is not a two-second deadline for the entire routine. Sending retains ABB's default behavior. Cleanup errors cannot mask the original communication fault. Each inspection still uses a new connection, without automatic retriggering.

## 怎么使用 / Loading

1. 先备份控制器。此目录的 MainModule.mod 是完整替换模块，和上一级的 MainModule 二选一，不能同时加载同名模块。 / Back up the controller. This is a complete replacement MainModule; load one version only.
2. 保留现有 user.sys、EIO.cfg 与相机方案。相机应为 TCP Server `192.168.3.66:8192`，触发为小写 `k`，每次触发返回上述一个四字节结果。 / Retain user.sys, EIO.cfg and the camera project. Configure the stated server and trigger, with one four-byte reply per trigger.
3. 本工位 `p100` 是拍照点，`p80{reg2}` 是本次取签格，`o14` 是取签吸盘。其他工位必须核对自己的点位及信号。 / In this cell p100 is the inspection target, p80{reg2} the current pick slot and o14 the label vacuum output. Adapt these to your own cell.
4. 通信故障后先排查，再按现场恢复步骤处理已吸取标签和程序指针。不要直接从 main 重跑，否则计数与当前标签可能不一致。 / Resolve communication faults and recover the held label and program pointer before restarting; restarting main can desynchronize the current label and counters.

## 验证范围 / Validation

已完成文本结构检查，并逐例行程序比较：main、k0～k4 去除注释后与现场原版一致。电脑协议测试用于验证报文规则，不代替 RAPID 编译。我已于 2026-12-10 完成此改进版的 RobotStudio 编译检查和实机运行验证，均通过。

Static structure checks and comment-free comparisons confirm that main and k0–k4 are unchanged. Computer protocol tests check the frame rules, not RAPID compilation. On 2026-12-10, I completed the RobotStudio compilation check and physical robot run for this revision; both passed.

加载前在对应 RobotWare 环境检查语法；低速验证蓝/白合格、两类 NG、错色原位放回、非法报文、相机断电和超时。故障时应停在拍照处且不执行贴标或正常放回。中文注释如显示乱码，应按控制器支持的编码导入。

Compile in the matching RobotWare environment before use. At low speed, verify both accepted colors, both NG results, wrong-color returns, malformed frames, power loss and timeouts. Faults must not initiate placement or normal return motions. Use a controller-supported text encoding if Chinese comments appear garbled.

原有 24 格取签、4 格贴标计数仍到末格后回零；这不代表已自动补料或移走产品，仍由现场 PLC 和装料流程保证。程序没有新增真空传感器检测，也没有改变 PLC 请求握手。

The existing counters still wrap after 24 pick slots and four placement slots. The PLC and loading process must ensure material replenishment and product removal. No vacuum sensing or PLC request-handshake changes are included.

参考 / Reference: [ABB RAPID 技术手册 / Technical reference](https://library.e.abb.com/public/b227fcd260204c4dbeb8a58f8002fe64/Rapid_instructions.pdf)（SocketConnect、SocketReceive、错误处理 / error handling）。

本次记录确认编译和实机运行通过，不表示下列全部故障场景均已逐项测试；具体测试次数、RobotWare 版本和故障注入记录未在此列出。

This record confirms successful compilation and a physical robot run, not completion of every fault scenario listed above. Test counts, the RobotWare version and fault-injection records are not specified here.
