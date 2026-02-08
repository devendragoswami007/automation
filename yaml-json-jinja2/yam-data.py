import yaml
from pprint import pprint

f =open("data/sw.yaml","r")
config_info = yaml.safe_load(f)
pprint(config_info)
f.close()
added_item = {
  'desc': 'Connected to server 10',
  'duplex': 'full',
  'intf_name': 'fa0/10',
  'speed': 1000
  }
config_info.append(added_item)
pprint(config_info)

f2 =open("data/sw.yaml", "w")
yaml.dump(config_info,f2)
f2.close()
