import os

LINE = (
    "I stopped between 4 and 5 because the man in wet socks keeps "
    "stabbing CLOSE DOOR like I am a microwave, and I wanted him "
    "to hear the building breathe."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
