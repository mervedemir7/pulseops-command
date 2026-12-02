# PulseOps Command — Kurumsal BT Olay Müdahale Rehberi (L1/L2 Runbook)

## 1. Amaç
Bu rehber, son kullanıcı bilgisayarlarında oluşan kimlik kilitleme, yazdırma kuyruğu tıkanması, VPN/DNS gecikmesi ve disk doluluğu vakalarına standartlaştırılmış müdahale adımlarını tanımlar.

## 2. Olay Matrisi ve SLA Hedefleri

| Kök Neden Kodu | Playbook ID | ITIL Öncelik | SLA Hedefi | Otonom Müdahale Aksiyonu |
| :--- | :--- | :--- | :--- | :--- |
| `AUTH_LOCKOUT_STORM` | `PB-SEC-01` | P1 Critical | 15 Dakika | VPN IP doğrulaması sonrası AD kilidi açma ve MFA tetikleme |
| `SPOOLER_MEMORY_LEAK` | `PB-END-02` | P1/P2 High | 60 Dakika | `spoolsv.exe` yeniden başlatma ve `.SPL` kuyruk temizliği |
| `DNS_VPN_STALE_CACHE` | `PB-NET-03` | P2 High | 60 Dakika | `ipconfig /flushdns` + `registerdns` + iç DNS testi |
| `DISK_TEMP_EXHAUSTION` | `PB-SYS-04` | P2 High | 60 Dakika | Temp / Windows Update önbellek temizliği |
