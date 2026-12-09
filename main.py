"""Describe Your Cat in One Line — one specific line about Ginger the tabby."""
import os

LINE = "Ginger, my orange tabby, holds his 4 a.m. meeting on my chest, murders the fern by noon, and bills me in kibble for the privilege."

def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE, "entry must be one line of 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
