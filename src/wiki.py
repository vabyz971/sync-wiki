from mwcleric import WikiggClient
from mwcleric.auth_credentials import AuthCredentials
from src.config import Config


def client_wiki():
    credentials = AuthCredentials(username=Config.WIKI_USERNAME, password=Config.WIKI_PASSWORD)
    try:
        client = WikiggClient(Config.WIKI_URL, credentials=credentials)
        return client
    except Exception as e:
        print(f"Erreur de connexion: {e}")

def update_wiki_page(page_title: str, lua_table, summary : str = None):
    client = client_wiki()
    page = client.client.pages[page_title]
    client.save(page, lua_table, summary, bot=True)


def update_wiki_module(page_title: str, lua_table, summary : str = None):
    client = client_wiki()
    page = client.client.pages[page_title]
    header = f"""
        -- DataBase: {page_title}
        -- Last Update: {get_current_date()}
        -- Description: Automate update bot wiki, sync  Google Sheet
        
        {lua_table}
    """
    client.save(page, header, summary, bot=True)


def get_current_date():
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")