import json
import unittest
from pathlib import Path

from src.anomaly_engine import AnomalyScoringEngine
from src.remediation_executor import AutonomousRemediator
from src.telemetry_collector import collect_fleet_telemetry


class TestPulseOpsCommand(unittest.TestCase):
    def setUp(self):
        cfg_path = Path(__file__).resolve().parent.parent / "config" / "playbooks.json"
        self.config = json.loads(cfg_path.read_text(encoding="utf-8"))
        self.engine = AnomalyScoringEngine(self.config)
        self.remediator = AutonomousRemediator(self.config["remediation_playbooks"])

    def test_fleet_telemetry_collection(self):
        fleet = collect_fleet_telemetry()
        self.assertGreaterEqual(len(fleet), 5)

    def test_auth_lockout_storm_classification(self):
        ep = {
            "endpoint_id": "TEST-01",
            "metrics": {
                "cpu_percent": 20,
                "ram_percent": 40,
                "disk_used_percent": 50,
                "failed_logins_15m": 15,
                "dns_latency_ms": 20,
                "spooler_ram_mb": 30,
            },
        }
        diag = self.engine.analyze_endpoint(ep)
        self.assertEqual(diag["root_cause"], "AUTH_LOCKOUT_STORM")
        self.assertEqual(diag["priority"], "P1_CRITICAL")

    def test_autonomous_remediation_reduces_risk(self):
        ep = collect_fleet_telemetry()[1]  # HR Spooler leak node
        diag = self.engine.analyze_endpoint(ep)
        rem = self.remediator.execute(ep, diag)
        self.assertTrue(rem["remediated"])
        self.assertLess(rem["post_heal_risk_score"], diag["risk_score"])


if __name__ == "__main__":
    unittest.main()
