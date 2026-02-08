import yaml
from pprint import pprint
from jinja2 import Environment,FileSystemLoader

 # Path where templates are stored
env = Environment(loader=FileSystemLoader("."))

#below one remove spaces and which can done on jinja script as well using - ahead %
# env = Environment(
#                     loader = FileSystemLoader("."),
#                     trim_blocks=True,
#                     lstrip_blocks=True)

# Load template file
template = env.get_template("templates/multi_sw_int.j2")

#load yaml file
with open("data/multi-int.yaml","r") as file :
    config_data = yaml.safe_load(file)

config_file = template.render(config_info = config_data)
print(config_file)






# import yaml
# from pprint import pprint
# from jinja2 import Environment,FileSystemLoader

# env = Environment(loader=FileSystemLoader("."))
# # Load template file
# template = env.get_template("templates/sw.j2")

# with open("data/sw.yaml","r") as file:
#     config_data = yaml.safe_load(file)
#     # print(config_data)

# output = template.render(config_info = config_data)
# print(output)
