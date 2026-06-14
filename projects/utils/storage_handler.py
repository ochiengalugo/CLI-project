import os
import json

DATA_FILE = os.path.join(os.path.dirname(__file__), "../data/storage.json")

def load_data():
    """Loads objects from JSON database file with error handling."""
    if not os.path.exists(DATA_FILE):
        return {"users": {}, "projects": {}, "tasks": {}}
    
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            # Ensure proper schema mapping
            return {
                "users": data.get("users", {}),
                "projects": data.get("projects", {}),
                "tasks": data.get("tasks", {})
            }
    except (json.JSONDecodeError, TypeError):
        print("[Warning] Storage file corrupted or malformed. Starting fresh.")
        return {"users": {}, "projects": {}, "tasks": {}}

def save_data(data):
    """Persists current state back to the storage.json file safely."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except IOError as e:
        print(f"[Error] Failed to write data data file: {e}")