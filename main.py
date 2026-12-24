import os

# v1 draft line
ENTRY = "I tried to stop you at 2 a.m.; you negotiated with the cheese."


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 100, len(ENTRY)
    assert len(ENTRY.split()) < 15, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
