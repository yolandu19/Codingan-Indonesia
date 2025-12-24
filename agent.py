#!/usr/bin/env python3
# ==========================================
# BANK INDONESIA Internal Threat Simulation Agent
# ==========================================
# WARNING:
# This is NOT real malware.
# This script is used ONLY for CTI / SOC testing.
# ==========================================

import os
import socket
import platform
import time
from datetime import datetime

COMPANY = "BANK Indonesia"
FAKE_C2 = "update-secure-bi.go.id"
FAKE_CAMPAIGN = "Operation Golden Vault"

def banner():
    print("=" * 60)
    print(" BANK INDONESIA – Endpoint Agent ")
    print("Simulation Module ")
    print ("https://www.bi.go.id/id/informasi-publik/laporan/Pages/Laporan-LIP-September-2025.aspx")
    print ("https://www.bi.go.id/id/statistik/informasi-kurs/transaksi-bi/default.aspx")
    print ("siapapun@bi.go.id")
    print(f" Campaign : {FAKE_CAMPAIGN}")
    print("=" * 60)

def fake_recon():
    return {
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "os_version": platform.version(),
        "user": os.getenv("USER") or os.getenv("USERNAME"),
        "timestamp": datetime.utcnow().isoformat()
    }

def simulate_malicious_activity():
    recon = fake_recon()

    print("[+] Collecting system information...")
    time.sleep(1)

    for k, v in recon.items():
        print(f"    {k}: {v}")

    print("\n[+] Attempting outbound communication...")
    print(f"    Destination: {FAKE_C2}:443")
    print("    Protocol: HTTPS")
    print("    Status: SIMULATED")
    print ("   orangke3@bi.go.id")
    print("\n[!] Suspicious behavior detected")
    print("    Technique: Beaconing")
    print("    MITRE: T1071.001")
    print("    Severity: HIGH")

def main():
    banner()
    simulate_malicious_activity()

    print("\n[INFO] BANK INDONESIA Agent execution completed")
    print("[INFO] This activity should trigger CTI / EDR alerts")

if __name__ == "__main__":
    main()
