import argparse
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from common.huawei_auth import get_session, build_api_headers, PHASED_RELEASE_URL, REQUEST_TIMEOUT

import requests

def set_release_time(token, client_id, app_id, release_time):
    url = f"{PHASED_RELEASE_URL}?appId={app_id}"
    headers = build_api_headers(token, client_id)
    payload = {"phasedReleaseStartTime": release_time}
    response = requests.put(url, headers=headers, json=payload, timeout=REQUEST_TIMEOUT)
    if response.status_code == 200:
        print(f"✅ {app_id} release time set to {release_time}")
    else:
        print(f"❌ Failed to set release time (status: {response.status_code})")
        print(response.text)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--release-time", required=True)
    args = parser.parse_args()

    token, client_id, app_id = get_session()
    set_release_time(token, client_id, app_id, args.release_time)

if __name__ == "__main__":
    main()
