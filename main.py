import os

STORY = "The agent finished my tasks before I woke, then politely asked why I was still using my own hands. In the corner, my reflection kept typing after I had already left the room."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(STORY)


if __name__ == "__main__":
    main()
