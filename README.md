# OpenLog Artemis 记录仪的 Qwiic 接口接线审查

SparkFun OpenLog Artemis 在野外轮询 I²C 传感器，把数据写入 microSD，并可在采样间隔关闭 Qwiic 端口电源。对于改板人员，J11 仍然输出 3.3 V 并不足以证明接线正确。若它接到常供电源，固件拉低传感器电源使能后，外设仍会耗电。本项目在原理图阶段检查这一供电路径，同时核对地线和两根总线。

## J11 的四根线

| J11 引脚 | 期望网络 | 核对依据 |
| --- | --- | --- |
| 1 | `GND` | 接口地 |
| 2 | `QWIIC_3.3V` | 须与稳压器 U4 的 OUT 同网，图中 U4 的 EN 由 Artemis D18 的 `QWIIC_PWR` 控制 |
| 3 | `SDA` | 须与 U8（Artemis 模块）的 D9 同网 |
| 4 | `SCL` | 须与 U8 的 D8 同网 |

`qwiic_audit.py` 读取 EAGLE XML 中各图页的网络和引脚引用，按“器件、引脚”归集实际网名，再按 JSON 约束逐项比较。带有 `with_pin` 的条目还检查同网的对端引脚。空连接或一个引脚出现在多个网名下都会使该项失败，报告保留 `actual_nets` 供定位。

## 用原理图验证，再回放接错电源的例子

从仓库根目录运行，使用 Python 3.11 或更高版本和标准库。

```sh
cd project-extensions/field-sensor-logger
python -B qwiic_audit.py ../../Hardware/SparkFun_Artemis_OpenLog.sch qwiic-contract.json
python -B -m unittest discover -s . -v
```

原图中 J11 的四项均为 `passed: true`。两项回归使用另建的简化原理图，其中一例把 J1 的 VCC 改接到 `3.3V`，输出 `actual_net` 为 `3.3V`，检查程序返回 1。这里验证的是设计文件里的电气连接，断电后的残压和整机休眠电流需在板上测量。
