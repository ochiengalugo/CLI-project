import json
import os

STORAGE_FILE = "data/storage.json"

def load_data():
    if not os.path.exists(STORAGE_FILE):
        
        os.makedirs(os.path.dirname(STORAGE_FILE), exist_ok=True)
        default_structure = {"users": {}, "projects": {}, "tasks": {}}
        with open(STORAGE_FILE, "w") as f:
            json.dump(default_structure, f, indent=4)
        return default_structure
    
    try:
        with open(STORAGE_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"users": {}, "projects": {}, "tasks": {}}

def save_data(data):
    os.makedirs(os.path.dirname(STORAGE_FILE), exist_ok=True)
    with open(STORAGE_FILE, "w") as f:
        json.dump(data, f, indent=4)