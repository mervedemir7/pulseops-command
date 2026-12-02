import json
from pathlib import Path

from src.anomaly_engine import AnomalyScoringEngine
from src.audit_reporter import export_incident_report
from src.remediation_executor import AutonomousRemediator
from src.telemetry_collector import collect_fleet_telemetry


def main():
    base_dir = Path(__file__).resolve().parent
    config = json.loads((base_dir / "config" / "playbooks.json").read_text(encoding="utf-8"))

    engine = AnomalyScoringEngine(config)
    remediator = AutonomousRemediator(config["remediation_playbooks"])
    fleet = collect_fleet_telemetry()

    results = []
    print("=" * 74)
    print("PULSEOPS COMMAND — AUTONOMOUS ENDPOINT TELEMETRY & REMEDIATION ENGINE")
    print("=" * 74)

    for ep in fleet:
        diagnosis = engine.analyze_endpoint(ep)
        remediation = remediator.execute(ep, diagnosis)
        results.append({
            "endpoint": ep,
            "diagnosis": diagnosis,
            "remediation": remediation,
        })
        print(
            f"[{diagnosis['priority']:11s}] {ep['endpoint_id']} ({ep['department']:15s}) | "
            f"Risk: {diagnosis['risk_score']:4.1f} -> {remediation['post_heal_risk_score']:4.1f} | "
            f"{diagnosis['root_cause']}"
        )

    report_file = export_incident_report(results, base_dir / "output")
    print("-" * 74)
    print(f"Otonom Olay Raporu Kaydedildi: {report_file}")


if __name__ == "__main__":
    main()
