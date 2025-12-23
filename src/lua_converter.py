def convert_to_lua_table(data):
    if not data:
        return "return {}"

    # Extraire les en-têtes de la première ligne et appliquer les filtres
    headers = [header.lower().replace(" ", "_") for header in data[0]['values'][0]]

    # Générer le tableau Lua
    lua_table = "return {\n"
    for value_range in data:
        values = value_range.get('values', [])
        for row in values[1:]:
            if row:  # Vérifie que la ligne n'est pas vide
                lua_row = "    {\n"
                for header, value in zip(headers, row):
                    # Remplacer les cellules vides par un espace vide
                    filtered_value = str(value) if value else ""
                    # Remplacer les virgules par des points dans les valeurs
                    filtered_value = filtered_value.replace(",", ".")
                    lua_row += f'        {header} = "{filtered_value}",\n'
                lua_row += "    },\n"
                lua_table += lua_row
    lua_table += "}"
    return lua_table
