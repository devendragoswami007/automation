from napalm import get_network_driver
import yaml
from datetime import datetime

with open("inventory/devices.yaml") as f:
    devices = yaml.safe_load(f)

device = devices["ios-sw1"]

driver = get_network_driver(device["platform"])
conn = driver(
    hostname=device["hostname"],
    username=device["username"],
    password=device["password"]
)

conn.open()

facts = conn.get_facts()
print(facts)
print("Hostname:", facts["hostname"])
print("Model:", facts["model"])
print("OS Version:", facts["os_version"])
interfaces = conn.get_interfaces()
print(interfaces)
for intf, data in interfaces.items():
    print(intf, "UP" if data["is_up"] else "DOWN")
configs = conn.get_config()
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

backup_file = f"backup_{device["hostname"]}_{timestamp}.cfg"
with open(backup_file.txt, "w") as f:
    f.write(configs["running"])

print(f"Backup saved: {backup_file}")

conn.close()
