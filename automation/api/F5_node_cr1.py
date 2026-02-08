import requests
import json
import urllib3

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# -------------------------------
# F5 Connection Details
# -------------------------------
F5_HOST = "https://122.176.94.196/"     # F5 management IP
USERNAME = "labtest"
PASSWORD = "Passw0rd@123"

# -------------------------------
# Nodes to Create
# -------------------------------
nodes = [
    {
        "name": "node_web_01",
        "address": "192.168.1.10",
        "description": "Web server 01"
    },
    {
        "name": "node_web_02",
        "address": "192.168.1.11",
        "description": "Web server 02"
    },
    {
        "name": "node_web_03",
        "address": "192.168.1.12",
        "description": "Web server 03"
    }
]

# -------------------------------
# REST API URL
# -------------------------------
url = f"{F5_HOST}/mgmt/tm/ltm/node"

headers = {
    "Content-Type": "application/json"
}

# -------------------------------
# Create Nodes
# -------------------------------
for node in nodes:
    response = requests.post(
        url,
        auth=(USERNAME, PASSWORD),
        headers=headers,
        data=json.dumps(node),
        verify=False
    )

    if response.status_code in [200, 201]:
        print(f"✅ Node created: {node['name']} ({node['address']})")
    elif response.status_code == 409:
        print(f"⚠️ Node already exists: {node['name']}")
    else:
        print(f"❌ Failed to create node: {node['name']}")
        print(f"Status Code: {response.status_code}")
        print(response.text)
