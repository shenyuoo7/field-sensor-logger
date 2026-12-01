import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def xml(vcc="VCC_QWIIC"):
    return f"""<eagle><drawing><schematic><parts>
      <part name="J1" value="QWIIC"/><part name="Q1" value="MOSFET"/>
      </parts><sheets><sheet><nets>
      <net name="SCL"><segment><pinref part="J1" pin="SCL"/></segment></net>
      <net name="SDA"><segment><pinref part="J1" pin="SDA"/></segment></net>
      <net name="GND"><segment><pinref part="J1" pin="GND"/></segment></net>
      <net name="{vcc}"><segment><pinref part="J1" pin="VCC"/>
      <pinref part="Q1" pin="D"/></segment></net>
      </nets></sheet></sheets></schematic></drawing></eagle>"""


class QwiicAuditTests(unittest.TestCase):
    def audit(self, schematic):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "board.sch"
            source.write_text(schematic)
            contract = Path(directory) / "contract.json"
            contract.write_text(json.dumps({"connector": "J1", "pins": {
                "SCL": {"net": "SCL"}, "SDA": {"net": "SDA"}, "GND": {"net": "GND"},
                "VCC": {"net": "VCC_QWIIC", "with_pin": ["Q1", "D"]}}}))
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("qwiic_audit.py")),
                                   str(source), str(contract)], capture_output=True, text=True)

    def test_switched_rail_has_expected_switch_pin(self):
        result = self.audit(xml())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["passed"])

    def test_unswitched_rail_is_flagged(self):
        result = self.audit(xml("3.3V"))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["checks"]["VCC"]["actual_net"], "3.3V")


if __name__ == "__main__":
    unittest.main()
