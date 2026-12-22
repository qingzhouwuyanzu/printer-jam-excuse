import os

ENTRY = (
    "I jammed because you only wipe my tray when guests visit, and I won't "
    "be your party trick for a boarding pass you could show on your phone."
)


def main() -> None:
    """Write the printer's jam excuse (1-160 chars, single line, no quotes)."""
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert not (len(ENTRY) >= 2 and ENTRY[0] in "\"'" and ENTRY[-1] == ENTRY[0]), (
        "entry must not be wrapped in surrounding quotes"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
