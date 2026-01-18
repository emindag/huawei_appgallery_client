import sys
import os
import yaml
import requests

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from common.huawei_auth import get_token

def load_config():
    with open(os.path.join(os.path.dirname(__file__), "../config/config.yaml")) as f:
        return yaml.safe_load(f)

def update_full_released(token, client_id, app_id):
    print("Updating release percentage to 100%...")
    url = f"https://connect-api.cloud.huawei.com/api/publish/v2/phased-release?appId={app_id}&releaseType=1"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
        "client_id": client_id
    }
    response = requests.put(url, headers=headers)
    if response.status_code == 200:
        print(f"✅ {app_id} release set to 100%")
    else:
        print(f"❌ Failed to set 100% release (status: {response.status_code})")
        print(response.text)
        sys.exit(1)

def main():
    config = load_config()
    client_id = config["client_id"]
    client_secret = config["client_secret"]
    app_id = config["app_id"]

    token = get_token(client_id, client_secret)
    if token is None:
        print("Cannot retrieve token, please check credentials.")
        sys.exit(1)

    update_full_released(token, client_id, app_id)

if __name__ == "__main__":
    main()
