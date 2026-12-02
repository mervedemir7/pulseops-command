# PulseOps Command — Autonomous Endpoint Telemetry & Self-Healing Engine

Kurumsal BT Destek (Help Desk L1/L2) ve Son Kullanıcı Sistem Yönetimi ekipleri için geliştirilmiş; uç nokta telemetrilerini analiz eden, ağırlıklı risk skoru hesaplayan ve tekrarlayan arızaları otonom playbook'larla çözen Python + Web Konsol projesidir.

## Canlı Demo (GitHub Pages)
Bu depo statik web konsolu (`index.html`) içerir. **Settings > Pages** üzerinden `main` dalını aktif ederek doğrudan tarayıcıda interaktif olay müdahale merkezini çalıştırabilirsiniz.

## Mimari Yapı

```text
pulseops-command/
├── config/
│   └── playbooks.json           # ITIL SLA hedefleri, risk ağırlıkları ve çözüm adımları
├── src/
│   ├── __init__.py
│   ├── telemetry_collector.py   # Kurumsal uç nokta metrik toplayıcı
│   ├── anomaly_engine.py        # Ağırlıklı risk skorlama ve kök neden analizi (RCA)
│   ├── remediation_executor.py  # Otonom iyileştirme (Self-Healing) motoru
│   └── audit_reporter.py        # Yapılandırılmış JSON olay raporu üretici
├── tests/
│   └── test_pulseops.py         # Otomatik birim testleri
├── docs/
│   └── INCIDENT_PLAYBOOK.md     # L1/L2 BT Destek Standart Operasyon Rehberi
├── index.html                   # Harvard SEAS / Enterprise SaaS Web Konsolu
├── main.py                      # Python CLI orkestrasyon motoru
└── README.md
```

## Çalıştırma

```bash
python main.py
python -m unittest discover -s tests -v
```
