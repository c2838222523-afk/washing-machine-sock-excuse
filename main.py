"""Washing machine sock excuse: Universe 323 has the extra sock."""
import os

LINE = "I ate nothing. Somewhere in Universe 323, a man is staring at three socks and blaming his machine."


def main():
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
