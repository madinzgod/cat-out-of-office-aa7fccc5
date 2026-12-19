import os

LINE = (
    "Out of office: my human's on vacation and left the cat in charge. "
    "Your email was sat on, approved by nobody, and filed under the rug; "
    "urgent items get knocked off the desk and promoted to floor."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
