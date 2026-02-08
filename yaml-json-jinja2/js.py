import yaml
import json
from pprint import pprint

with open("data/sw.json","r") as file:
 config_info = json.load(file)
pprint(config_info)

added_item = {
  'desc': 'Connected to server 10',
  'duplex': 'full',
  'intf_name': 'fa0/10',
  'speed': 1000
  }
config_info.append(added_item)
pprint(config_info)

with open("data/sw.json-data2", "w") as file:
 json.dump(config_info,file,indent=2)
