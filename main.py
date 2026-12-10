import os

EXCUSE = (
    "Sorry, Mr. Patel was walking his tortoise on a lead, "
    "and overtaking felt like a hate crime."
)


def main():
    if not EXCUSE.strip() or "\n" in EXCUSE or len(EXCUSE) > 120:
        raise ValueError("excuse must be one non-empty line of at most 120 characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
