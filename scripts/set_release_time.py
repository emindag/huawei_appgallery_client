import argparse
import sys
import os
import yaml
import requests
import json

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from common.huawei_auth import get_token

def load_config():
    with open(os.path.join(os.path.dirname(__file__), "../config/config.yaml")) as f:
        return yaml.safe_load(f)

def set_release_time(token, client_id, app_id, release_time):
    print(f"Setting release time to {release_time}")
    url = f"https://connect-api.cloud.huawei.com/api/publish/v2/phased-release?appId={app_id}"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
        "client_id": client_id
    }
    payload = {
        "phasedReleaseStartTime": release_time
    }
    response = requests.put(url, headers=headers, data=json.dumps(payload))
    if response.status_code == 200:
        print(f"{app_id} release time successfully set to {release_time}")
    else:
        print(f"❌ Failed to set release time (status code: {response.status_code})")
        print(response.text)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--release-time", required=True)
    args = parser.parse_args()

    config = load_config()
    client_id = config["client_id"]
    client_secret = config["client_secret"]
    app_id = config["app_id"]

    token = get_token(client_id, client_secret)
    if token is None:
        print("Token retrieval failed.")
        sys.exit(1)

    set_release_time(token, client_id, app_id, args.release_time)

if __name__ == "__main__":
    main()
