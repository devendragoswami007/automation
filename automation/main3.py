import yaml
from netmiko import ConnectHandler
from jinja2 import Environment, FileSystemLoader

# Load device inventory
with open("inven/sw_inv1.yaml", "r") as f:
    devices = yaml.safe_load(f)["devices"]

# Load configuration data
with open("data/config_data1.yaml", "r") as f:
    config_data = yaml.safe_load(f)
    print("CONFIG DATA LOADED:")
    print(config_data)

# Load Jinja2 templates
env = Environment(loader=FileSystemLoader("templates"),)

for device in devices:
    print("\n====================================")
    print(f"Connecting to {device['hostname']}")
    print("====================================")
    
    template = env.get_template("sw1.j2")
    

    # Render configuration
    rendered_config = template.render(
        hostname=device["hostname"],
        **config_data
    )

    print("\nGenerated Configuration:")
    print("------------------------------------")
    print(rendered_config)
    print("------------------------------------")


    # Connect to device
    net_connect = ConnectHandler(
        device_type=device["device_type"],
        host=device["host"],
        username=device["username"],
        password=device["password"],
    )


    # Send configuration
    output = net_connect.send_config_set(rendered_config.splitlines())
    print("\nDevice Output:")
    print(output)

    # Save configuration to startup-config
    print("\nSaving configuration...")
    net_connect.save_config()

    # Disconnect
    net_connect.disconnect()
    print(f"Configuration saved on {device['hostname']}")

print("\n✅ All devices configured and saved successfully!")