import os

LINE = 'The robot mop waits until guests arrive to announce, "I found the spill from Tuesday, but I\'m not here to judge"\u2014then judges.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
