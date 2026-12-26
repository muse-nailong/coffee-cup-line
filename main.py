import os

ENTRY = "3 PM update: I've been empty since noon, holding only hope and ring stains—refill me before I start unionizing with the stapler."


def main():
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
