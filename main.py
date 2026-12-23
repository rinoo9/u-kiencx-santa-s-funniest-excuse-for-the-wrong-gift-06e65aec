import os

LINE = (
    "Ho ho ho, sorry Timmy: your list said 'a pony,' Mrs. Claus read "
    "'a phony,' so enjoy this $12 hobby horse -- the real one is at "
    "your cousin's."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return path


if __name__ == "__main__":
    main()
