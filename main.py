import json


def load_config():
    with open("config.json", "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    config = load_config()

    print("Movies to monitor:\n")

    for movie in config["movies"]:
        print(movie["name"])

        for theatre in movie["theatres"]:
            print(" -", theatre)


if __name__ == "__main__":
    main()
