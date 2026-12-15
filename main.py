import os

LINE = (
    "I deployed on Friday at 4:59pm; by 5:01 the pager, my manager, "
    "and my weekend were all in the same group chat."
)


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
