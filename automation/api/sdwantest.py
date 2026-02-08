import requests
import urllib3
from pprint import pprint

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

VMANAGE_HOST = "https://10.10.20.90"
USERNAME = "admin"
PASSWORD = "C1sco12345"

session = requests.Session()
session.verify = False


def vmanage_login():
    login_url = f"{VMANAGE_HOST}/j_security_check"
    payload = {
        "j_username": USERNAME,
        "j_password": PASSWORD
    }

    response = session.post(login_url, data=payload)
    if response.status_code != 200 or "html" in response.text.lower():
        raise Exception("vManage login failed")


def get_all_devices():
    url = f"{VMANAGE_HOST}/dataservice/device"
    response = session.get(url)
    response.raise_for_status()
    return response.json()["data"]


if __name__ == "__main__":
    vmanage_login()
    devices = get_all_devices()
    pprint(devices)

    # for device in devices:
    #     print(
    #         f"HostName: {device.get('host-name')}, "
    #         f"System IP: {device.get('system-ip')}, "
    #         f"Device Type: {device.get('device-type')}, "
    #         f"Reachability: {device.get('reachability')}"
        # )