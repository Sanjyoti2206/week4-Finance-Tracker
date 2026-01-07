import json
import os
from datetime import datetime

DATA_FILE = "data/expenses.json"
BACKUP_DIR = "data/backup"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []

def save_expenses(expenses):
    os.makedirs(BACKUP_DIR, exist_ok=True)

    if os.path.exists(DATA_FILE):
        backup_name = f"{BACKUP_DIR}/expenses_{datetime.now().strftime('%Y%m%d%H%M%S')}.json"
        os.rename(DATA_FILE, backup_name)

    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

def export_to_csv(expenses, filename):
    import csv
    os.makedirs("data/exports", exist_ok=True)

    with open(f"data/exports/{filename}", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "amount", "category", "description"])
        writer.writeheader()
        writer.writerows(expenses)
