import json
import os

FILE = "tasks.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

tasks = load_tasks()

while True:
    print("\n--- TODO LIST ---")
    print("1. Ajouter une tâche")
    print("2. Voir les tâches")
    print("3. Marquer comme terminée")
    print("4. Supprimer une tâche")
    print("5. Quitter")

    choice = input("Choix: ")

    if choice == "1":
        task = input("Nouvelle tâche: ")
        tasks.append({"task": task, "done": False})
        save_tasks(tasks)
        print("Tâche ajoutée !")

    elif choice == "2":
        if not tasks:
            print("Aucune tâche.")
        else:
            for i, task in enumerate(tasks):
                status = "✔" if task["done"] else "✘"
                print(f"{i + 1}. [{status}] {task['task']}")

    elif choice == "3":
        num = int(input("Numéro de tâche: ")) - 1
        if 0 <= num < len(tasks):
            tasks[num]["done"] = True
            save_tasks(tasks)
            print("Tâche mise à jour !")

    elif choice == "4":
        num = int(input("Numéro de tâche à supprimer: ")) - 1
        if 0 <= num < len(tasks):
            tasks.pop(num)
            save_tasks(tasks)
            print("Tâche supprimée !")

    elif choice == "5":
        break

    else:
        print("Choix invalide.")