import os

TEXT = (
    "3pm. Your mug here, bone-dry since 11, watching you nod through "
    "a meeting you're muted in. Refill me before you volunteer us "
    "for something."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(
            f"entry text must be 1-160 characters, got {len(TEXT)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
