import os
from dotenv import load_dotenv
import yaml

load_dotenv()

def load_config():
    with open('../config.yaml', 'r') as f:
        return yaml.safe_load(f)

CONFIG = load_config()

class Config:
    GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
    GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    WIKI_URL = os.getenv("WIKI_URL")
    WIKI_USERNAME = os.getenv("WIKI_USERNAME")
    WIKI_PASSWORD = os.getenv("WIKI_PASSWORD")
    SHEETS_TO_PAGES = CONFIG['sheets_to_pages']
