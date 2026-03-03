import json
import os
from datetime import datetime

FILE = "depenses.json"

def load_depenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_depenses(depenses):
    with open(FILE, "w") as f:
        json.dump(depenses, f, indent=4)

depenses = load_depenses()

while True:
    print("\n--- GESTION DES DÉPENSES ---")
    print("1. Ajouter une dépense")
    print("2. Voir les dépenses")
    print("3. Marquer comme exécutée")
    print("4. Supprimer une dépense")
    print("5. Quitter")

    choice = input("Choix: ")

    if choice == "1":
        nom = input("Nom de la dépense: ")
        montant = float(input("Montant (€): "))
        date = datetime.now().strftime("%d/%m/%Y")

        depenses.append({
            "nom": nom,
            "montant": montant,
            "date": date,
            "executee": False
        })

        save_depenses(depenses)
        print("✅ Dépense ajoutée !")

    elif choice == "2":
        if not depenses:
            print("Aucune dépense enregistrée.")
        else:
            total = 0
            for i, d in enumerate(depenses):
                status = "✔" if d["executee"] else "✘"
                print(f"{i+1}. [{status}] {d['nom']} - {d['montant']}€ ({d['date']})")
                if d["executee"]:
                    total += d["montant"]
            print(f"\n💵 Total des dépenses exécutées : {total}€")

    elif choice == "3":
        num = int(input("Numéro de la dépense: ")) - 1
        if 0 <= num < len(depenses):
            depenses[num]["executee"] = True
            save_depenses(depenses)
            print("✅ Dépense marquée comme exécutée !")

    elif choice == "4":
        num = int(input("Numéro à supprimer: ")) - 1
        if 0 <= num < len(depenses):
            depenses.pop(num)
            save_depenses(depenses)
            print("🗑 Dépense supprimée !")

    elif choice == "5":
        break

    else:
        print("Choix invalide.")