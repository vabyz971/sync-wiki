import os
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from src.config import Config

def get_gsheet_data():
    # Authenticate using the service account credentials file
    scopes = [
                "https://www.googleapis.com/auth/spreadsheets",
                "https://www.googleapis.com/auth/drive"
            ]
    creds = Credentials.from_service_account_file(
        Config.GOOGLE_APPLICATION_CREDENTIALS, scopes=scopes)

    print(f"Connecting to Google Sheets API")
    service = build('sheets', 'v4', credentials=creds)
    sheet = service.spreadsheets()

    # Prepare ranges for each sheet
    ranges = [f"{config['sheet_name']}!{config['range']}" for config in Config.SHEETS_TO_PAGES]

    result = sheet.values().batchGet(
        spreadsheetId=Config.GOOGLE_SHEET_ID,
        ranges=ranges
    ).execute()

    print(f"Google Sheets result: {result.get('valueRanges',[])}")
    return result.get('valueRanges', [])
