import argparse
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from common.huawei_auth import get_session, build_api_headers, PHASED_RELEASE_URL, REQUEST_TIMEOUT

import requests

def update_percentage(token, client_id, app_id, percentage):
    url = f"{PHASED_RELEASE_URL}?appId={app_id}"
    headers = build_api_headers(token, client_id)
    payload = {"percentage": percentage}
    response = requests.put(url, headers=headers, json=payload, timeout=REQUEST_TIMEOUT)
    if response.status_code == 200:
        print("✅ Percentage successfully updated.")
    else:
        print(f"❌ Update failed (status: {response.status_code})")
        print(response.text)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--percentage", type=float, required=True)
    args = parser.parse_args()

    token, client_id, app_id = get_session()
    update_percentage(token, client_id, app_id, args.percentage)

if __name__ == "__main__":
    main()
