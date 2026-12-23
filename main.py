import os

LINE = (
    "I'm at 3%: tell my charger I loved it, and "
    "delete that 2 a.m. screenshot folder before I go dark."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
