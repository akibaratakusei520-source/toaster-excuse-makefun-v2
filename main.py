import os

LINE = (
    "I didn't burn it; after three years of you jamming in frozen bagels "
    "and never emptying my crumb tray, I finally served breakfast exactly "
    "how you treat me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
