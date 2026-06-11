import json
import os

FILE_PATH = "data/database.json"


def load_data():
    if not os.path.exists(FILE_PATH):
        return {"users": []}

    try:
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"users": []}


def save_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)