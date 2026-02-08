import yaml
from pprint import pprint
from jinja2 import Environment,FileSystemLoader
from netmiko import ConnectHandler


devices = [{
    'device_type': 'cisco_ios',
    'host':   '192.168.78.10',
    'username': 'netg',
    'password': 'netg',  
},
{
    'device_type': 'cisco_ios',
    'host':   '192.168.78.20',
    'username': 'netg',
    'password': 'netg',  
},
{
    'device_type': 'cisco_ios',
    'host':   '192.168.78.30',
    'username': 'netg',
    'password': 'netg',  
}
]

for device in devices:
 # Path where templates are stored
    env = Environment(loader=FileSystemLoader("."))
    template = env.get_template("templates/sw_config.j2")

    with open("data/config-data.yaml","r") as file:
        config = yaml.safe_load(file)

    output = template.render(config_info=config)
    # print(output)
    config_commands = output.splitlines()

    net_connect = ConnectHandler(**device)
    output = net_connect.send_command('show ip int brief | ex un')
    print(output)

    output = net_connect.send_config_set(config_commands)
    print(output)