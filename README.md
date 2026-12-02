# OpenLog 记录仪传感器扩展接口电气连接审查系统

为低功耗记录仪的 Qwiic 扩展口建立逐脚接线约束，读取 EAGLE 原理图并核对供电、地与 I2C 总线。报告列出实际网络和期望连接，供改板时检查传感器供电域及信号线。

**[查看核心源码 · `qwiic_audit.py`](qwiic_audit.py)**

[test_portfolio.py](test_portfolio.py) · [qwiic-contract.json](qwiic-contract.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python qwiic_audit.py vendor/OpenLog_Artemis/Hardware/SparkFun_Artemis_OpenLog.sch qwiic-contract.json
python -B -m unittest discover -s . -v
```

## 验证范围

静态检查中，OpenLog 原版原理图的四个引脚均符合接线要求。在测试图中把扩展口供电改接常供 3.3 V 后，报告列出 J11 供电脚的实际网名和期望电源网。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

随仓附有 OpenLog_Artemis 的相关设计文件及许可，供本地复现。[文件来源与版本](UPSTREAM.md)
