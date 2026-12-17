import os

LINE = "My dad said 'never pay a plumber, YouTube is free' — three floods later, YouTube has my house, the plumber has my savings."


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
