""" JSON funktioner """

import json
import os

TODO_FILE = 'todos.json'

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
        # ensure_ascii=False gör att ÅÄÖ ser bra ut i textfilen