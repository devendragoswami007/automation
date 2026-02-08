import yaml
from getpass import getpass
from netmiko import ConnectHandler
from jinja2 import Environment, FileSystemLoader

# -----------------------------
# Load inventory
# -----------------------------
with open("inven/sw_inv2.yaml") as f:
    inventory = yaml.safe_load(f)

with open("data/config_data2.yaml") as f:
    config_data = yaml.safe_load(f)

username = inventory["defaults"]["username"]
device_type = inventory["defaults"]["device_type"]

# Ask password once (local switch user)
password = getpass("Enter local switch password: ")

# Load Jinja template
env = Environment(loader=FileSystemLoader("."))
template = env.get_template("templates/sw2.j2")

print("\n===== SWITCH CONFIGURATION START =====\n")

# -----------------------------
# Device loop
# -----------------------------
for dev in inventory["devices"]:

    device = {
        "device_type": device_type,
        "host": dev["ip"],
        "username": username,
        "password": password,
        "secret": password,
    }

    rendered_config = template.render(config_data)

    print(f"Connecting to {dev['name']} ({dev['ip']})")

    try:
        conn = ConnectHandler(**device)
        conn.enable()

        output = conn.send_config_set(rendered_config.splitlines())
        print("\n--- CONFIG OUTPUT ---")
        print(output)
        print("---------------------\n")

        # Save configuration to startup-config
        print("\nSaving configuration...")
        conn.save_config()

    except Exception as e:
        print(f"FAILED: {dev['name']} -> {e}")

    else:
        conn.disconnect()
        print(f"SUCCESS: {dev['name']}")

print("\n===== SWITCH CONFIGURATION END =====\n")