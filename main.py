import os

LINE = (
    "Auto-reply from the cat: my human is on vacation, so I've promoted "
    "myself, sat on your email, and scheduled it after my third nap — "
    "anything marked urgent gets knocked off the desk first."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
