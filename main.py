import os

SENTENCE = (
    "Alarm still buzzing, I sniff yesterday's shirt off the chair, tell "
    "myself it's good for one more wear and nobody will notice, and swear "
    "tonight, definitely tonight, I'll do the laundry instead of feeding the chair."
)

assert 1 <= len(SENTENCE) <= 240
assert SENTENCE.strip() == SENTENCE and SENTENCE.endswith(".")


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)


if __name__ == "__main__":
    main()
