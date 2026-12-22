import os

TEXT = (
    "3pm. Your mug here, bone-dry since 11, watching you nod through "
    "a meeting you're muted in. Refill me before you volunteer us "
    "for something."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
