import json
from pathlib import Path
from typing import Dict, List


def export_incident_report(records: List[Dict], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "pulseops_incident_report.json"

    summary = {
        "total_endpoints_scanned": len(records),
        "incidents_detected": sum(1 for r in records if r["diagnosis"]["root_cause"] != "HEALTHY_BASELINE"),
        "autonomously_resolved": sum(1 for r in records if r["remediation"]["remediated"]),
        "endpoints": records,
    }
    report_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    return report_path
