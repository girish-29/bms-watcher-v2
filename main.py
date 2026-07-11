from bms import fetch
from telegram import send
import json


def load_config():
    with open("config.json", "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    config = load_config()

    print("Configuration loaded.\n")

    for movie in config["movies"]:
        print(movie["name"])

    print()

    fetch(None)

    send("test")


if __name__ == "__main__":
    main()
