import os

LINE = (
    "Auto-reply: my human's on vacation; the cat's in charge. Your email "
    "was sat on, approved by nobody, and buried under the rug. Replies in "
    "3–5 business naps; emergencies, shake the treat bag."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
