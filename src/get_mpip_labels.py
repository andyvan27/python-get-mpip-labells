import os
from dotenv import load_dotenv
import msal
import requests

# Load .env file
load_dotenv()

TENANT_ID = os.getenv("TENANT_ID")
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPE = ["https://graph.microsoft.com/.default"]
GRAPH_ENDPOINT = "https://graph.microsoft.com/beta/security/informationProtection/sensitivityLabels"


def get_access_token():
    app = msal.ConfidentialClientApplication(
        CLIENT_ID,
        authority=AUTHORITY,
        client_credential=CLIENT_SECRET
    )

    result = app.acquire_token_silent(SCOPE, account=None)

    if not result:
        result = app.acquire_token_for_client(scopes=SCOPE)

    if "access_token" not in result:
        raise Exception(f"Failed to obtain token: {result}")

    return result["access_token"]


def list_sensitivity_labels():
    token = get_access_token()
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(GRAPH_ENDPOINT, headers=headers)

    if response.status_code != 200:
        raise Exception(f"Graph API error: {response.status_code} {response.text}")

    labels = response.json().get("value", [])

    print("\n=== Sensitivity Labels ===")
    for label in labels:
        print(f"- {label.get('name')} (ID: {label.get('id')})")


if __name__ == "__main__":
    list_sensitivity_labels()
