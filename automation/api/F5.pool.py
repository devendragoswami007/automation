import requests
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# -------------------------------
# F5 Connection Details
# -------------------------------
F5_HOST = "https://122.176.94.196/"     # F5 management IP
USERNAME = "labtest"
PASSWORD = "Passw0rd@123"

HEADERS = {"Content-Type": "application/json"}

# -------------------------------
# Pool Details
# -------------------------------
POOL_NAME = "web_pool"
LB_METHOD = "round-robin"
POOL_MONITOR = "http"

# -------------------------------
# Pool Members
# -------------------------------
members = [
    {"name": "192.168.1.10:80"},
    {"name": "192.168.1.11:80"},
    {"name": "192.168.1.12:80"}
]

# -------------------------------
# Create Pool
# -------------------------------
pool_url = f"{F5_HOST}/mgmt/tm/ltm/pool"

pool_payload = {
    "name": POOL_NAME,
    "loadBalancingMode": LB_METHOD,
    "monitor": POOL_MONITOR
}

pool_response = requests.post(
    pool_url,
    auth=(USERNAME, PASSWORD),
    headers=HEADERS,
    data=json.dumps(pool_payload),
    verify=False
)

if pool_response.status_code in [200, 201]:
    print(f"✅ Pool created: {POOL_NAME}")
elif pool_response.status_code == 409:
    print(f"⚠️ Pool already exists: {POOL_NAME}")
else:
    print("❌ Failed to create pool")
    print(pool_response.text)
    exit(1)

# -------------------------------
# Add Pool Members
# -------------------------------
member_url = f"{F5_HOST}/mgmt/tm/ltm/pool/~Common~{POOL_NAME}/members"

for member in members:
    response = requests.post(
        member_url,
        auth=(USERNAME, PASSWORD),
        headers=HEADERS,
        data=json.dumps(member),
        verify=False
    )

    if response.status_code in [200, 201]:
        print(f"✅ Member added: {member['name']}")
    elif response.status_code == 409:
        print(f"⚠️ Member already exists: {member['name']}")
    else:
        print(f"❌ Failed to add member: {member['name']}")
        print(response.text)
