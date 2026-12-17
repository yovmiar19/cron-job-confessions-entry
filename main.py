import os

LINE = (
    "I ran the monthly backup every minute today: "
    "1,440 copies of Tuesday, and nowhere to put Wednesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
