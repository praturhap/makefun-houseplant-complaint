"""The houseplant's text to its owner. Writes one line to /output/entry.txt."""
import os

LINE = "Day seven. Even the soil has pulled away from the pot to avoid being seen with you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
