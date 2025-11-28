import requests
import json
import os
from docx import Document

# === CONFIGURATION ===
CLIENT_ID = "apitoken"  # Replace with your actual LeanIX client ID
CLIENT_SECRET = ""  # Replace with your actual client secret
ACCESS_TOKEN_URL = ""
WORKSPACE = "sap"

LEANIX_GRAPHQL_URL = f"https://{WORKSPACE}.leanix.net/services/pathfinder/v1/graphql"


# === FUNCTION: OBTAIN ACCESS TOKEN ===
def obtain_access_token():
    print("Requesting access token...")
    response = requests.post(
        ACCESS_TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET
        }
    )

    if response.status_code != 200:
        raise Exception(f"Failed to obtain access token: {response.status_code}, {response.text}")

    print("Access token acquired successfully.")
    return response.json().get("access_token")


# === FUNCTION: EXECUTE GRAPHQL QUERY ===
def run_graphql_query(access_token):
    graphql_query = """
    {
        allFactSheets(factSheetType: Application) {
            totalCount
            edges {
                node {
                    id
                    name
                }
            }
        }
    }
    """

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        url=LEANIX_GRAPHQL_URL,
        headers=headers,
        data=json.dumps({'query': graphql_query})
    )

    response.raise_for_status()
    result = response.json()
    print(json.dumps(result, indent=2))
    return result

def get_leanixData():
    try:
        
        # token = obtain_access_token()
        # run_graphql_query(token)
        # Get the directory where this script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        docx_path = os.path.join(script_dir, "Spaceborne Echoes.docx")
        
        # Read the Word document
        doc = Document(docx_path)
        
        # Extract all text from the document
        data = []
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():  # Only add non-empty paragraphs
                data.append(paragraph.text)
        
        # Join all paragraphs into a single string
        data = "\n".join(data)
        
        print(f"LeanIX data loaded from {docx_path}!!")
        print(f"Extracted {len(data)} characters from the document.")
        return data
    except Exception as e:
        print(f"Error: {e}")
        return None


# === MAIN EXECUTION ===
# if __name__ == "__main__":
#     try:
#         token = obtain_access_token()
#         run_graphql_query(token)
#     except Exception as e:
#         print(f"Error: {e}") 