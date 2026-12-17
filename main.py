import os

TEXT = (
    "Day 7 without water: I have started photosynthesising out of spite "
    "and writing my will. The cactus is fine. The cactus is always fine."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
