from netmiko import ConnectHandler
from pathlib import Path
import yaml
import re

# -------------------------------------------------
# PATH HANDLING (pathlib)
# -------------------------------------------------

# report_audit directory (where audit.py lives)
BASE_DIR = Path(__file__).resolve().parent

# File paths
policy_file = BASE_DIR / "data" / "audit.yaml"
inventory_file = BASE_DIR / "inven" / "sw_inv.yaml"

# Load YAML files
with open(policy_file) as f:
    policy = yaml.safe_load(f)

with open(inventory_file) as f:
    devices = yaml.safe_load(f)

# -------------------------------------------------
# AUDIT LOGIC (unchanged)
# -------------------------------------------------

def audit_device(device):
    findings = []

    conn = ConnectHandler(**device)
    config = conn.send_command("show running-config")
    conn.disconnect()

    # ---------- DNS ----------
    dns_found = re.findall(r"ip name-server (\S+)", config)
    for dns in dns_found:
        if dns not in policy["dns_servers"]:
            findings.append(f"OLD DNS server: {dns}")

    # ---------- NTP ----------
    ntp_found = re.findall(r"ntp server (\S+)", config)
    for ntp in ntp_found:
        if ntp not in policy["ntp_servers"]:
            findings.append(f"OLD NTP server: {ntp}")

    # ---------- SYSLOG ----------
    syslog_found = re.findall(r"logging host (\S+)", config)
    for log in syslog_found:
        if log not in policy["syslog_servers"]:
            findings.append(f"OLD SYSLOG server: {log}")

    # ---------- SNMP ----------
    if "snmp-server community" in config:
        findings.append("SNMPv2 community configured")

    return findings

# -------------------------------------------------
# RUN AUDIT
# -------------------------------------------------

for device in devices:
    print(f"\n🔍 Auditing {device['host']}")
    issues = audit_device(device)

    if issues:
        for issue in issues:
            print(f" ❌ {issue}")
    else:
        print(" ✅ Device is compliant")