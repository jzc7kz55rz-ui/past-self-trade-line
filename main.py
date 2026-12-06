import os

ENTRY = "That 'can't lose' leveraged long you're about to open? The chart isn't whispering your name — that's the liquidation engine clearing its throat."
MAX_CHARS = 280  # the gate accepts 1..280 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
