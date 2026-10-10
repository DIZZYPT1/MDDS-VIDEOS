try:
    import msal
except ImportError:
    msal = None

import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
# 'common' supports both personal Microsoft accounts and work/school accounts
AUTHORITY = "https://login.microsoftonline.com/common"
SCOPES = ["Files.ReadWrite", "User.Read"]
BASE_DIR = '/var/data' if os.path.exists('/var/data') else ('/data' if os.path.exists('/data') else os.path.dirname(os.path.abspath(__file__)))
CACHE_FILE = os.path.join(BASE_DIR, "token_cache.bin")

def build_msal_app(cache=None):
    if not msal:
        return None
    return msal.ConfidentialClientApplication(
        CLIENT_ID, authority=AUTHORITY,
        client_credential=CLIENT_SECRET, token_cache=cache
    )

def _load_cache():
    if not msal:
        return None
    cache = msal.SerializableTokenCache()
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            cache.deserialize(f.read())
    return cache

def _save_cache(cache):
    if cache.has_state_changed:
        with open(CACHE_FILE, "w") as f:
            f.write(cache.serialize())

def get_auth_url(session, redirect_uri):
    flow = build_msal_app().initiate_auth_code_flow(SCOPES, redirect_uri=redirect_uri)
    session["flow"] = flow
    return flow["auth_uri"]

def process_auth_callback(session, args):
    cache = _load_cache()
    result = build_msal_app(cache).acquire_token_by_auth_code_flow(session.get("flow", {}), args)
    if "error" in result:
        return False, result.get("error_description")
    _save_cache(cache)
    return True, None

def get_graph_token():
    cache = _load_cache()
    app = build_msal_app(cache)
    accounts = app.get_accounts()
    if accounts:
        # We try to get token silently using the refresh token stored in cache
        result = app.acquire_token_silent(SCOPES, account=accounts[0])
        if result and "access_token" in result:
            _save_cache(cache)
            return result['access_token']
    return None

def download_excel_from_onedrive(local_path):
    """Downloads Zero_Out_Method_Data.xlsx from the root of OneDrive to a local temp file"""
    token = get_graph_token()
    if not token:
        raise Exception("Not authenticated with Microsoft Graph. Please go to /auth/login first.")
    
    headers = {"Authorization": f"Bearer {token}"}
    url = "https://graph.microsoft.com/v1.0/me/drive/root:/Zero_Out_Method_Data.xlsx:/content"
    
    response = requests.get(url, headers=headers, timeout=10)
    
    if response.status_code == 200:
        with open(local_path, 'wb') as f:
            f.write(response.content)
        return True
    elif response.status_code == 404:
        # File doesn't exist yet on OneDrive, which is fine, we will create it locally and upload it
        return False
    else:
        raise Exception(f"Failed to download file from OneDrive: {response.text}")

def upload_excel_to_onedrive(local_path):
    """Uploads the local temp file to the root of OneDrive, replacing the existing one"""
    token = get_graph_token()
    if not token:
        raise Exception("Not authenticated with Microsoft Graph. Please go to /auth/login first.")
        
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    }
    url = "https://graph.microsoft.com/v1.0/me/drive/root:/Zero_Out_Method_Data.xlsx:/content"
    
    with open(local_path, 'rb') as f:
        data = f.read()
        
    response = requests.put(url, headers=headers, data=data, timeout=15)
    
    if response.status_code not in [200, 201]:
        raise Exception(f"Failed to upload file to OneDrive: {response.text}")
    return True

import urllib.parse

def upload_client_document_to_onedrive(local_path, filename, last_name, first_name, dob):
    """Uploads a client document to a specific folder in OneDrive"""
    token = get_graph_token()
    if not token:
        raise Exception("Not authenticated with Microsoft Graph. Please go to /auth/login first.")
        
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/octet-stream"
    }
    
    # Create folder name: Last Name, First Name DOB
    # Strip any dangerous characters from the folder name
    safe_last = str(last_name or "").replace('/', '').replace('\\', '').strip()
    safe_first = str(first_name or "").replace('/', '').replace('\\', '').strip()
    safe_dob = str(dob or "").replace('/', '-').strip()
    
    folder_name = f"{safe_last}, {safe_first} {safe_dob}"
    safe_folder = urllib.parse.quote(folder_name)
    safe_filename = urllib.parse.quote(filename)
    
    url = f"https://graph.microsoft.com/v1.0/me/drive/root:/Zero_Out_Method_Clients/{safe_folder}/{safe_filename}:/content"
    
    with open(local_path, 'rb') as f:
        data = f.read()
        
    response = requests.put(url, headers=headers, data=data, timeout=15)
    
    if response.status_code not in [200, 201]:
        raise Exception(f"Failed to upload client document to OneDrive: {response.text}")
    return True
