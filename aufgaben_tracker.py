import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt # type: ignore / график
import csv

DB_NAME = "aufgaben.db"


# 1 Datenbank initialisieren / Инициализация базы данных

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS aufgaben (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titel TEXT NOT NULL,
            beschreibung TEXT,
            faelligkeit TEXT,
            prioritaet TEXT,
            status TEXT DEFAULT 'offen'
        )
    ''')
    conn.commit()
    conn.close()

def add_task(titel, beschreibung, faelligkeit, prioritaet):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO aufgaben (titel, beschreibung, faelligkeit, prioritaet)
        VALUES (?, ?, ?, ?)
    ''', (titel, beschreibung, faelligkeit, prioritaet))
    conn.commit()
    conn.close()
    print("Aufgabe hinzugefügt!")

def list_tasks(filter_status=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if filter_status:
        cursor.execute("SELECT * FROM aufgaben WHERE status=?", (filter_status,))
    else:
        cursor.execute("SELECT * FROM aufgaben")
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def update_task_status(task_id, status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE aufgaben SET status=? WHERE id=?", (status, task_id))
    conn.commit()
    conn.close()
    print("Status aktualisiert!")

def delete_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM aufgaben WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    print("Aufgabe gelöscht!")


# 2 Export und Visualisierung / вывод

def export_csv(filename="aufgaben_export.csv"):
    tasks = list_tasks()
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Titel", "Beschreibung", "Fälligkeitsdatum", "Priorität", "Status"])
        writer.writerows(tasks)
    print(f"Aufgaben exportiert in {filename}")

def plot_task_status():
    tasks = list_tasks()
    offen = sum(1 for t in tasks if t[5] == "offen")
    erledigt = sum(1 for t in tasks if t[5] == "erledigt")
    
    plt.bar(["Offen", "Erledigt"], [offen, erledigt], color=["orange", "green"])
    plt.title("Status der Aufgaben")
    plt.ylabel("Anzahl")
    plt.show()


# 3. CLI-Menü / строка выбора действий

def main_menu():
    while True:
        print("\n--- Personalaufgaben Tracker ---")
        print("1. Aufgabe hinzufügen")
        print("2. Aufgaben anzeigen")
        print("3. Status aktualisieren")
        print("4. Aufgabe löschen")
        print("5. Exportieren als CSV")
        print("6. Statusdiagramm anzeigen")
        print("0. Beenden")
        choice = input("Wählen Sie eine Option: ")
        
        if choice == "1":
            titel = input("Titel: ")
            beschreibung = input("Beschreibung: ")
            faelligkeit = input("Fälligkeitsdatum (YYYY-MM-DD): ")
            prioritaet = input("Priorität (Niedrig/Mittel/Hoch): ")
            add_task(titel, beschreibung, faelligkeit, prioritaet)
        elif choice == "2":
            tasks = list_tasks()
            if not tasks:
                print("Keine Aufgaben vorhanden.")
            else:
                for t in tasks:
                    print(f"{t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]} | {t[5]}")
        elif choice == "3":
            task_id = int(input("ID der Aufgabe für Statusaktualisierung: "))
            status = input("Neuer Status (offen/erledigt): ")
            update_task_status(task_id, status)
        elif choice == "4":
            task_id = int(input("ID der Aufgabe zum Löschen: "))
            delete_task(task_id)
        elif choice == "5":
            export_csv()
        elif choice == "6":
            plot_task_status()
        elif choice == "0":
            print("Programm wird beendet...")
            break
        else:
            print("Ungültige Option!")

if __name__ == "__main__":
    init_db()
    main_menu()
