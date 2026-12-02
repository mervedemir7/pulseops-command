from datetime import datetime, timezone
from typing import Dict, List


def collect_fleet_telemetry() -> List[Dict]:
    """Returns realistic enterprise endpoint telemetry snapshots across departments."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return [
        {
            "endpoint_id": "IST-FIN-014",
            "hostname": "FIN-MUHASEBE-014",
            "user": "cagri.ozturk@kurumsal.local",
            "department": "Finance",
            "os": "Windows 11 Pro 23H2",
            "ip_address": "10.24.12.44",
            "metrics": {
                "cpu_percent": 34.0,
                "ram_percent": 58.0,
                "disk_used_percent": 61.0,
                "failed_logins_15m": 14,
                "dns_latency_ms": 18,
                "spooler_ram_mb": 42
            },
            "collected_at": now
        },
        {
            "endpoint_id": "IST-HR-008",
            "hostname": "HR-IK-008",
            "user": "zeynep.aydin@kurumsal.local",
            "department": "Human Resources",
            "os": "Windows 11 Pro 23H2",
            "ip_address": "10.24.18.19",
            "metrics": {
                "cpu_percent": 89.5,
                "ram_percent": 91.2,
                "disk_used_percent": 54.0,
                "failed_logins_15m": 0,
                "dns_latency_ms": 21,
                "spooler_ram_mb": 1840
            },
            "collected_at": now
        },
        {
            "endpoint_id": "ANK-SLS-022",
            "hostname": "SLS-SATIS-022",
            "user": "kaan.yildirim@kurumsal.local",
            "department": "Sales",
            "os": "Windows 11 Pro 24H2",
            "ip_address": "172.16.40.105",
            "metrics": {
                "cpu_percent": 29.0,
                "ram_percent": 49.0,
                "disk_used_percent": 47.0,
                "failed_logins_15m": 1,
                "dns_latency_ms": 480,
                "spooler_ram_mb": 38
            },
            "collected_at": now
        },
        {
            "endpoint_id": "IST-ENG-003",
            "hostname": "ENG-YAZILIM-003",
            "user": "irem.ozturk@kurumsal.local",
            "department": "Engineering",
            "os": "Ubuntu 24.04 LTS",
            "ip_address": "10.24.30.12",
            "metrics": {
                "cpu_percent": 46.0,
                "ram_percent": 67.0,
                "disk_used_percent": 94.5,
                "failed_logins_15m": 0,
                "dns_latency_ms": 14,
                "spooler_ram_mb": 0
            },
            "collected_at": now
        },
        {
            "endpoint_id": "IST-IT-001",
            "hostname": "IT-DESTEK-001",
            "user": "merve.demir@kurumsal.local",
            "department": "IT Operations",
            "os": "Windows 11 Enterprise",
            "ip_address": "10.24.10.5",
            "metrics": {
                "cpu_percent": 22.0,
                "ram_percent": 44.0,
                "disk_used_percent": 39.0,
                "failed_logins_15m": 0,
                "dns_latency_ms": 11,
                "spooler_ram_mb": 35
            },
            "collected_at": now
        }
    ]
