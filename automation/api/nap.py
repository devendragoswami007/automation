from napalm import get_network_driver
import yaml
from datetime import datetime
import os

with open("inventory/devices1.yaml") as f:
    devices = yaml.safe_load(f)


for device in devices:
    driver = get_network_driver(device["platform"])
    # driver = get_network_driver("ios")
    conn = driver(
    hostname=device["hostname"],
    username=device["username"],
    password=device["password"]
)

    conn.open()

    # facts = conn.get_facts()
    # print(facts)
    # print("Hostname:", facts["hostname"])
    # print("Model:", facts["model"])
    # print("OS Version:", facts["os_version"])
    # interfaces = conn.get_interfaces()
    # print(interfaces)
    # for intf, data in interfaces.items():
    #     print(intf, "UP" if data["is_up"] else "DOWN")
    # Backup Running Config
        # ----------------------------
    configs = conn.get_config()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_dir = "backups"
    os.makedirs(backup_dir, exist_ok=True)

    backup_file = os.path.join(
    backup_dir,
    f"{device['hostname']}_{timestamp}.cfg"
)
    
    with open(backup_file, "w") as f:
        f.write(configs["running"])

    print(f"Backup saved: {backup_file}")

    conn.close()
