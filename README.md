# OpenLog 记录仪传感器扩展接口电气连接审查系统

为低功耗记录仪的 Qwiic 扩展口建立逐脚接线约束，读取 EAGLE 原理图并核对供电、地与 I2C 总线。报告列出实际网络和期望连接，供改板时检查传感器供电域及信号线。

## 逐脚核对 Qwiic 接口

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/field-sensor-logger
python qwiic_audit.py vendor/OpenLog_Artemis/Hardware/SparkFun_Artemis_OpenLog.sch qwiic-contract.json
python -B -m unittest discover -s . -v
```

静态检查中，OpenLog 原版原理图的四个引脚均符合接线要求。在测试图中把扩展口供电改接常供 3.3 V 后，报告列出 J11 供电脚的实际网名和期望电源网。

## 实现与文档

- [查看核心源码 · qwiic_audit.py](project-extensions/field-sensor-logger/qwiic_audit.py)
- [记录仪固件](Firmware) · [电路板设计](Hardware) · [固件构建](COMPILE_BINARY.md)
- [接口、输入格式与示例](project-extensions/field-sensor-logger/IMPLEMENTATION.md)

## 开源组件与许可

SparkFun OpenLog Artemis 提供记录仪原理图与固件。 [SparkFun OpenLog Artemis 固定版本](https://github.com/sparkfun/OpenLog_Artemis/tree/f9c8e66b7da6f27a4bf9be55016c5b9231b9fb22) · [构建文档](README.upstream.md) · [许可说明](LICENSE.md)
