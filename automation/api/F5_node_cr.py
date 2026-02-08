import requests
import json
import urllib3

# Disable SSL warnings (common in labs)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# -------------------------------
# F5 Connection Details
# -------------------------------
F5_HOST = "https://122.176.94.196/"     # F5 management IP
USERNAME = "labtest"
PASSWORD = "Passw0rd@123"



# -------------------------------
# Node Details
# -------------------------------
NODE_NAME = "node_web_01"
NODE_IP = "192.168.1.10"
DESCRIPTION = "Web server node"

# -------------------------------
# REST API URL
# -------------------------------
url = f"{F5_HOST}/mgmt/tm/ltm/node"

payload = {
    "name": NODE_NAME,
    "address": NODE_IP,
    "description": DESCRIPTION
}

headers = {
    "Content-Type": "application/json"
}

# -------------------------------
# API Call
# -------------------------------
response = requests.post(
    url,
    auth=(USERNAME, PASSWORD),
    headers=headers,
    data=json.dumps(payload),
    verify=False
)

# -------------------------------
# Result Handling
# -------------------------------
if response.status_code in [200, 201]:
    print("✅ Node created successfully")
    print(json.dumps(response.json(), indent=2))
else:
    print("❌ Failed to create node")
    print(f"Status Code: {response.status_code}")
    print(response.text)
