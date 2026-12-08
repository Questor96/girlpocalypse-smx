import os
from pathlib import Path

import gspread

def gspread_auth():
    filepath = Path(__file__).parent.parent / ".secrets/gcs_service_account_secrets.json"
    gc = gspread.service_account(filepath)
    return gc

if __name__ == "__main__":
    gc = gspread_auth()
    print(gc.list_spreadsheet_files())