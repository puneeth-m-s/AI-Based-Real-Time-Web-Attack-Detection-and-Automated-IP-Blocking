#!/usr/bin/env python3

import time
import json
import subprocess
import os

ATTACK_FILES = ["/root/attacks.txt", "/root/generated_attacks.txt"]

attack_patterns = []

for file in ATTACK_FILES:
    if os.path.exists(file):
        with open(file, "r") as f:
            attack_patterns.extend([line.strip() for line in f if line.strip()])


ALERT_FILE = "/var/ossec/logs/alerts/alerts.json"
blocked_ips = set()

print("=== WAZUH REAL-TIME AUTO IP BLOCKER STARTED ===")

def block_ip(ip):
    if ip in blocked_ips:
        return

    print(f"[!] Blocking IP: {ip}")

    subprocess.call(["iptables", "-I", "INPUT", "-s", ip, "-j", "DROP"])
    blocked_ips.add(ip)

    # Verify
    rules = subprocess.check_output(["iptables", "-L", "INPUT", "-n"]).decode()
    if ip in rules:
        print(f"[✓] VERIFIED: {ip} successfully blocked\n")
    else:
        print(f"[✗] ERROR: Failed to block {ip}\n")

def extract_ip(alert):
    # Try all possible locations
    return (
        alert.get("data", {}).get("srcip") or
        alert.get("srcip") or
        alert.get("agent", {}).get("ip")
    )

def detect_attack(alert):
    alert_str = json.dumps(alert).lower()

    for pattern in attack_patterns:
        if pattern.lower() in alert_str:
            return True

    return False


def monitor():
    with open(ALERT_FILE, "r") as f:
        f.seek(0, os.SEEK_END)

        while True:
            line = f.readline()
            if not line:
                time.sleep(0.5)
                continue

            try:
                alert = json.loads(line)

                rule_level = alert.get("rule", {}).get("level", 0)
                rule_id = alert.get("rule", {}).get("id", "Unknown")

                if rule_level >= 12:
                    src_ip = extract_ip(alert)

                    if src_ip and src_ip != "127.0.0.1":
                        print(f"[+] High severity alert detected (Rule {rule_id})")
                        block_ip(src_ip)

            except Exception as e:
                continue

if __name__ == "__main__":
    monitor()

