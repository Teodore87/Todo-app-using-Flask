""" Todo-app som använder Flask """

from flask import Flask, render_template, request, redirect, url_for
# Flask: Gör så att Python kan prata "webb" (HTTP)
# render_template: Kopplar ihop Python med HTML-filer
# request: Flasks sätt att lyssna på - "Vad skickade användaren till mig?" (formulärdata)
# redirect, url_for: Sidans "GPS", skickar användaren till rätt sida när det önskas
from json_functions import *
# json_functions: För att göra det snyggare och lite mer lättläst. (json_functions.py)
# json: Gör om python-listor till text som kan sparas på disken. En "Översättare".
from datetime import datetime
# datetime: Pythons bibliotek för att kunna få fram datum och klockslag.

app = Flask(__name__)

@app.route('/')
def home():
    mina_todos = read_todos()
    day_today = datetime.now().date()               # <-- Dagens datum (utan klockslag)

    # Behöver gå igenom lista för att räkna ut dagar kvar för varje uppgift
    for task in mina_todos:
        # Kollar om uppgiften har en deadline och om den är klar
        if task.get('deadline') and not task['done']:
            try:
                # 1. Gör om textsträngen till ett riktigt datum
                deadline_date = datetime.strptime(task['deadline'], "%Y-%m-%d").date()

                # 2. Räkna matte (Deadline minus idag)
                days_left = (deadline_date - day_today).days

                # 3. Skapa en snygg text baserat på resultatet
                if days_left < 0:
                    task['msg'] = f"⚠ Försenad med {abs(days_left)} dagar!"
                    task['color'] = "#d32f2f" # Röd
                elif days_left == 0:
                    task['msg'] = f"🔥 Deadline är idag"
                    task['color'] = "#f57c00" # Orange
                else:
                    task['msg'] = f"⏳ {days_left} dagar kvar..."
                    task['color'] = "#388e3c" # Grön

            except ValueError:
                pass # Om datumet var konstigt skrivet så ignoreras det.

    return render_template('index.html', mina_todos=mina_todos)

@app.route('/add', methods=['POST'])
def add_todo():
    adding_todo = request.form.get('todo')
    deadline_input = request.form.get('deadline')   # <-- Hämtar datumet

    """ Tillägg av tidstämpel """
    now = datetime.now()                            # <-- Hämtar den exakta tiden just nu
    time_stamp = now.strftime("%Y-%m-%d %H:%M")     # <-- Gör om till snygg text

    if adding_todo:                                 # <-- Extrakoll, spara bara om det faktiskt finns text
        current_todos = read_todos()                # <-- Hämtar lista
        new_todo = {                                # <-- Skapar ett Dictionary (ett objekt)
            "task": adding_todo,
            "done": False,                          # <-- Inga uppgifter är avklarade från start
            "date": time_stamp,                     # <-- Ny nyckel för timestamp
            "deadline": deadline_input,             # <-- Sparar datumet
        }
        current_todos.append(new_todo)              # <-- Ändrar/Lägger till
        save_todos(current_todos)                   # <-- Sparar den nya listan
    return redirect(url_for('home'))


@app.route('/delete/<int:index>')                   # 1. <int:index> för att få med i routen. Tar emot index ifrån HTML-filen
def remove_todo(index):                             # 2. Tar emot index-variabeln i funktionen
    current_todos = read_todos()
    try:
        current_todos.pop(index)
        save_todos(current_todos)
    except:
        print("Något gick fel, index kanske saknas?")
    return redirect(url_for('home'))

@app.route('/toggle/<int:index>')
def toggle_todo(index):
    todos = read_todos()
    try:
        todos[index]['done'] = not todos[index]['done']
        save_todos(todos)
    except IndexError:
        pass                                        # Om indexet är fel görs inget, bara skickar tillbaka
    return redirect(url_for('home'))