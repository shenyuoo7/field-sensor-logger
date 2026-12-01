# OpenLog Artemis Qwiic schematic contract

This audit reads the real Eagle XML schematic and checks the four J11 Qwiic pins using a reviewable contract. Pin 2 must sit on QWIIC_3.3V with the output of U4. Pins 3 and 4 must reach the Artemis SDA and SCL pads, and pin 1 must be ground. The report includes actual nets for failures. The regression tests substitute a synthetic schematic with an unswitched supply to demonstrate the check.

In the upstream schematic, U4 is an AP2112 regulator. Its enable net is QWIIC_PWR and its output net also reaches the QWIIC_3.3V test point. This is a connectivity review. The measured rail ramp, board DRC, pull-up values and microSD write transients need separate evidence.

## Replay

```text
python -B portfolio/qwiic_audit.py Hardware/SparkFun_Artemis_OpenLog.sch portfolio/qwiic-contract.json
```

## Regression checks

```text
python -B -m unittest discover -s portfolio -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
