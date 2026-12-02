from typing import Dict


class AnomalyScoringEngine:
    """Computes weighted Risk Score (0-100) and performs Root Cause Classification."""

    def __init__(self, config: Dict):
        self.weights = config["risk_weights"]
        self.sla_map = config["sla_targets_minutes"]

    def analyze_endpoint(self, endpoint: Dict) -> Dict:
        m = endpoint["metrics"]

        # Normalize each telemetry dimension to [0, 100]
        cpu_score = min(100.0, max(0.0, (m["cpu_percent"] - 40.0) * 1.8))
        ram_score = min(100.0, max(0.0, (m["ram_percent"] - 50.0) * 2.1))
        disk_score = min(100.0, max(0.0, (m["disk_used_percent"] - 70.0) * 3.5))
        auth_score = min(100.0, m["failed_logins_15m"] * 7.5)
        net_score = min(100.0, max(0.0, (m["dns_latency_ms"] - 40.0) * 0.25))

        weighted_risk = (
            cpu_score * self.weights["cpu_spike"]
            + ram_score * self.weights["ram_pressure"]
            + disk_score * self.weights["disk_exhaustion"]
            + auth_score * self.weights["auth_anomalies"]
            + net_score * self.weights["network_degradation"]
        )
        risk_score = round(min(100.0, weighted_risk), 1)

        # Deterministic Root Cause Classification
        if m["failed_logins_15m"] >= 10:
            root_cause = "AUTH_LOCKOUT_STORM"
            summary = f"15 dakikada {m['failed_logins_15m']} basarisiz giris denemesi — AD hesap kilidi."
        elif m["spooler_ram_mb"] >= 800:
            root_cause = "SPOOLER_MEMORY_LEAK"
            summary = f"Print Spooler bellek sizintisi ({m['spooler_ram_mb']} MB RAM tuketimi)."
        elif m["dns_latency_ms"] >= 250:
            root_cause = "DNS_VPN_STALE_CACHE"
            summary = f"Yuksek DNS cozumleme gecikmesi ({m['dns_latency_ms']} ms) — VPN rota hatasi."
        elif m["disk_used_percent"] >= 90.0:
            root_cause = "DISK_TEMP_EXHAUSTION"
            summary = f"Kritik disk dolulugu (%{m['disk_used_percent']}) — Sistem performansi dusuk."
        else:
            root_cause = "HEALTHY_BASELINE"
            summary = "Tum sistem ve ag metrikleri saglikli."

        # ITIL Priority Mapping
        if root_cause == "HEALTHY_BASELINE":
            priority = "P4_LOW"
        elif risk_score >= 45.0 or root_cause == "AUTH_LOCKOUT_STORM":
            priority = "P1_CRITICAL"
        elif risk_score >= 25.0:
            priority = "P2_HIGH"
        else:
            priority = "P3_MEDIUM"

        return {
            "risk_score": risk_score,
            "root_cause": root_cause,
            "summary": summary,
            "priority": priority,
            "sla_minutes": self.sla_map[priority],
        }
