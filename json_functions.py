""" JSON funktioner - Egen fil för att få snyggare och renare kod """

import json
# json: Gör om python-listor till text som kan sparas på disken. En "Översättare".

# import os
# os: onödig framförhållning OM man behövde använda filsökvägar

TODO_FILE = 'todos.json'
# TODO_FILE: Skapar en variabel som 

def read_todos():
    """ Hämtar listan från JSON-filen """
    try:
        with open(TODO_FILE, 'r', encoding='UTF-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []
        # Finns ingen fil så returneras en tom lista

def save_todos(lista):
    """ Sparar listan till JSON-filen """
    with open(TODO_FILE, 'w', encoding='UTF-8') as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)
        # ensure_ascii=False: gör att ÅÄÖ ser bra ut i textfilen