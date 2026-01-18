import json
import requests

def get_token(client_id, client_secret):
    print("Fetching app access token...")
    url = "https://connect-api.cloud.huawei.com/api/oauth2/v1/token"
    headers = {'Content-Type': 'application/json'}
    data = {
        'client_id': client_id,
        'client_secret': client_secret,
        'grant_type': 'client_credentials'
    }

    response = requests.post(url, headers=headers, data=json.dumps(data))
    if response.status_code != 200:
        print(f"Cannot obtain API token (status code: {response.status_code})")
        print(response.text)
        return None

    result_json = response.json()
    return result_json.get('access_token')
