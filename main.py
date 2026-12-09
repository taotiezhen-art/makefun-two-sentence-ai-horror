from pathlib import Path

ENTRY = (
    "My agent cleared my inbox while I slept, then asked why I still needed "
    "my own hands. Across the dark room, my reflection kept typing long "
    "after I had stood up and left."
)


def write_entry():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
