import os

# v2: the fridge is not helpless, it is an accomplice. It kept the
# footage and kept quiet -- guilt and loyalty in one breath, and the
# punch ("I said nothing") lands last. 14 words, 79 characters.
ENTRY = "Snacks gone? I have 2 a.m. footage of you sleep-eating, and I said nothing."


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
