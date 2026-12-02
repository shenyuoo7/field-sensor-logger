# OpenLog 记录仪传感器扩展接口电气连接审查系统

为低功耗记录仪的 Qwiic 扩展口建立逐脚接线约束，读取 EAGLE 原理图并核对供电、地与 I2C 总线。报告列出实际网络和期望连接，供改板时检查传感器供电域及信号线。

## 系统源码

系统采用 [OpenLog_Artemis](https://github.com/sparkfun/OpenLog_Artemis/tree/f9c8e66b7da6f27a4bf9be55016c5b9231b9fb22) 的源码快照，点击下列目录或文件即可查看实现。

- [记录仪固件](Firmware)
- [电路板设计](Hardware)
- [固件构建](COMPILE_BINARY.md)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `qwiic_audit.py`](project-extensions/field-sensor-logger/qwiic_audit.py)**

[扩展说明、输入样例及运行步骤](project-extensions/field-sensor-logger/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/field-sensor-logger`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

