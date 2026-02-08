from netmiko import ConnectHandler
import yaml
import re
from openpyxl import Workbook

with open("data/audit.yaml") as f:
    policy = yaml.safe_load(f)

with open("inven/sw_inv.yaml") as f:
    devices = yaml.safe_load(f)

def audit_device(device,policy):
    findings = []

    conn = ConnectHandler(**device)
    config = conn.send_command("show running-config")
    conn.disconnect()

    # ---------- DNS ----------
    dns_found = re.findall(r"ip name-server (\S+)", config)
    for dns in dns_found:
        if dns not in policy["dns_servers"]:
            findings.append([device["host"], "DNS", "OLD", dns])

    # ---------- NTP ----------
    ntp_found = re.findall(r"ntp server (\S+)", config)
    for ntp in ntp_found:
        if ntp not in policy["ntp_servers"]:
            findings.append([device["host"], "NTP", "OLD", ntp])

    # ---------- SYSLOG ----------
    syslog_found = re.findall(r"logging host (\S+)", config)
    for log in syslog_found:
        if log not in policy["syslog_servers"]:
            findings.append([device["host"], "SYSLOG", "OLD", log])

    # ---------- SNMP ----------
    if "snmp-server community" in config:
        findings.append([device["host"], "SNMP", "OLD (v2)", "community present"])

    # snmp_hosts = re.findall(r"snmp-server host (\S+)", config)
    # for host in snmp_hosts:
    #     if host not in policy["snmp"]["allowed_hosts"]:
    #         findings.append(f"OLD SNMP host: {host}")

    return findings

# ---------- Run Audit ----------
all_findings = []

for device in devices:
    device_findings = audit_device(device, policy)
    all_findings.extend(device_findings)

# ---------- EXPORT TO EXCEL ----------
wb = Workbook()
ws = wb.active
ws.title = "Audit Report"

ws.append(["Device IP", "Item", "Status", "Value"])

for row in all_findings:
    ws.append(row)

wb.save("network_audit_report.xlsx")

print("\n📊 Audit exported to network_audit_report.xlsx")