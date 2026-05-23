import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from common.huawei_auth import get_session, build_api_headers, PHASED_RELEASE_URL, REQUEST_TIMEOUT

import requests

def update_full_released(token, client_id, app_id):
    url = f"{PHASED_RELEASE_URL}?appId={app_id}&releaseType=1"
    headers = build_api_headers(token, client_id)
    response = requests.put(url, headers=headers, timeout=REQUEST_TIMEOUT)
    if response.status_code == 200:
        print(f"✅ {app_id} release set to 100%")
    else:
        print(f"❌ Failed to set 100% release (status: {response.status_code})")
        print(response.text)
        sys.exit(1)

def main():
    token, client_id, app_id = get_session()
    update_full_released(token, client_id, app_id)

if __name__ == "__main__":
    main()
