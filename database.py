import json
import os

DATABASE_FILE = "students_db.json"

def load_database():
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_database(db):
    with open(DATABASE_FILE, "w") as f:
        json.dump(db, f, indent=4)