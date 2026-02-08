import yaml, json
from pprint import pprint

with open("data/sw.yaml", "r") as file:
  config_info = yaml.safe_load(file)


with open("data/convet-yam-json-data.json", "w") as file:
  json.dump(config_info, file, indent=2)