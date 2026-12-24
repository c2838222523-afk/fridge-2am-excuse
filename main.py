import os

ENTRY = "I hid nothing. Ask the you from 1 AM."


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 100
    assert len(ENTRY.split()) <= 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
