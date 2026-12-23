import os

LINE = "Yes, I ate your left argyle on the 40-degree cotton cycle and it's in my filter now; years of pocket coins and shredded tissues, so I took wages in knitwear."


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
