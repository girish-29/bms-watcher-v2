import json
import os

STATE_FILE = "state.json"


def load():
    if not os.path.exists(STATE_FILE):
        return {}

    with open(STATE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save(data):
    with open(STATE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
