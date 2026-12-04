"""Entry for the make.fun bounty: The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = "Sorry for the 'k' — I read all three paragraphs twice, cried a little, and 'k' was the only reply my hands could still type."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
