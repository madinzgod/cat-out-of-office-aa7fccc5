import os

LINE = (
    "Auto-reply: my human's on vacation; the cat's in charge. I sat on "
    "your email, filed it under the rug, and promoted urgent items to the "
    "floor. Emergencies: shake the treat bag, then wait by the bowl."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
