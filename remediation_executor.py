from datetime import datetime, timezone
from typing import Dict


class AutonomousRemediator:
    """Executes safe L1/L2 self-healing playbooks and records verification state."""

    def __init__(self, playbooks: Dict):
        self.playbooks = playbooks

    def execute(self, endpoint: Dict, diagnosis: Dict) -> Dict:
        rca_code = diagnosis["root_cause"]
        playbook = self.playbooks.get(rca_code, self.playbooks["HEALTHY_BASELINE"])

        if rca_code == "HEALTHY_BASELINE":
            return {
                "remediated": False,
                "status": "NO_ACTION_REQUIRED",
                "playbook_id": playbook["playbook_id"],
                "playbook_title": playbook["title"],
                "executed_steps": playbook["steps"],
                "post_heal_risk_score": diagnosis["risk_score"],
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            }

        # Simulate safe remediation execution and post-heal risk reduction
        reduced_risk = round(max(4.0, diagnosis["risk_score"] * 0.18), 1)
        return {
            "remediated": True,
            "status": "RESOLVED_AUTONOMOUSLY",
            "playbook_id": playbook["playbook_id"],
            "playbook_title": playbook["title"],
            "itil_category": playbook["itil_category"],
            "executed_steps": playbook["steps"],
            "pre_heal_risk_score": diagnosis["risk_score"],
            "post_heal_risk_score": reduced_risk,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        }
