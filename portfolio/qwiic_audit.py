"""Check the OpenLog Artemis Qwiic connection contract in Eagle XML."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def audit(source, contract):
    schematic = ET.parse(source).find("./drawing/schematic")
    if schematic is None:
        raise ValueError("expected an Eagle XML schematic")
    connector = contract["connector"]
    parts = {node.attrib["name"] for node in schematic.findall("./parts/part")}
    if connector not in parts:
        raise ValueError(f"connector {connector} is absent")
    nets_by_pin = defaultdict(set)
    for net in schematic.findall("./sheets/sheet/nets/net"):
        for pin in net.findall("./segment/pinref"):
            nets_by_pin[(pin.attrib["part"], pin.attrib["pin"])].add(net.attrib["name"])
    checks = {}
    if not contract["pins"]:
        raise ValueError("empty pin contract")
    for pin, expected in contract["pins"].items():
        expected_net = expected["net"]
        actual_nets = nets_by_pin[(connector, pin)]
        peer = expected.get("with_pin")
        if peer is not None and (not isinstance(peer, list) or len(peer) != 2):
            raise ValueError(f"invalid with_pin for {connector}.{pin}")
        peer_ok = peer is None or nets_by_pin[tuple(peer)] == {expected_net}
        checks[pin] = {
            "expected_net": expected_net,
            "actual_net": next(iter(actual_nets)) if len(actual_nets) == 1 else None,
            "actual_nets": sorted(actual_nets),
            "with_pin": peer,
            "passed": actual_nets == {expected_net} and peer_ok,
        }
    return {"connector": connector, "checks": checks,
            "passed": all(check["passed"] for check in checks.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schematic", type=Path)
    parser.add_argument("contract", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.schematic, json.loads(args.contract.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ET.ParseError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(not report["passed"])


if __name__ == "__main__":
    raise SystemExit(main())
