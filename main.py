from src.gsheet import get_gsheet_data
from src.lua_converter import convert_to_lua_table
from src.wiki import update_wiki_module
from src.config import Config

def main():
    print(f"Start")
    print(f"Get google sheets data")
    data = get_gsheet_data()
    for value_range, config in zip(data, Config.SHEETS_TO_PAGES):
        lua_table = convert_to_lua_table([value_range])
        print(f"update page: {config['page_title']}, and table: {lua_table}")
        update_wiki_module(config['page_title'], lua_table,"Auto update google sheet")

if __name__ == "__main__":
    main()
