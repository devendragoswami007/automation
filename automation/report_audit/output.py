from netmiko import ConnectHandler
from pprint import pprint
cisco1 = { 
    "device_type": "cisco_ios",
    "host": "192.168.78.10",
    "username": "netg",
    "password": "netg",
}

# Show command that we execute.
command = "show ip int brief"

with ConnectHandler(**cisco1) as net_connect:
    output = net_connect.send_command(command, use_textfsm=True)

# Automatically cleans-up the output so that only the show output is returned
print()
print(output.splitlines()[-1].split(" "))
pprint(output)
# pprint(output[0]["ip_address"])