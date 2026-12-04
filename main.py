import os

# Entry for make.fun: The Worst Excuse for Replying k to a Three-Paragraph Message.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Sorry for the 'k' — I read all three paragraphs twice, cried a little, and 'k' was the only reply my hands could still type."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
