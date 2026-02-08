from netmiko import ConnectHandler
import yaml
import re

with open("data/audit.yaml") as f:
    policy = yaml.safe_load(f)

with open("inven/sw_inv.yaml") as f:
    devices = yaml.safe_load(f)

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

    # snmp_hosts = re.findall(r"snmp-server host (\S+)", config)
    # for host in snmp_hosts:
    #     if host not in policy["snmp"]["allowed_hosts"]:
    #         findings.append(f"OLD SNMP host: {host}")

    return findings

# ---------- Run Audit ----------
for device in devices:
    print(f"\n🔍 Auditing {device['host']}")
    issues = audit_device(device)

    if issues:
        for issue in issues:
            print(f" ❌ {issue}")
    else:
        print(" ✅ Device is compliant")