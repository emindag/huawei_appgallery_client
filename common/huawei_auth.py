import sys
import os
import yaml
import requests

PHASED_RELEASE_URL = "https://connect-api.cloud.huawei.com/api/publish/v2/phased-release"
REQUEST_TIMEOUT = 15

def load_config():
    path = os.path.join(os.path.dirname(__file__), "../config/config.yaml")
    with open(path) as f:
        return yaml.safe_load(f)

def get_token(client_id, client_secret):
    url = "https://connect-api.cloud.huawei.com/api/oauth2/v1/token"
    headers = {"Content-Type": "application/json"}
    data = {
        "client_id": client_id,
        "client_secret": client_secret,
        "grant_type": "client_credentials",
    }
    response = requests.post(url, headers=headers, json=data, timeout=REQUEST_TIMEOUT)
    if response.status_code != 200:
        return None
    return response.json().get("access_token")

def get_session():
    config = load_config()
    client_id = config["client_id"]
    client_secret = config["client_secret"]
    app_id = config["app_id"]
    token = get_token(client_id, client_secret)
    if token is None:
        print("Token retrieval failed. Please check credentials.")
        sys.exit(1)
    return token, client_id, app_id

def build_api_headers(token, client_id):
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
        "client_id": client_id,
    }
