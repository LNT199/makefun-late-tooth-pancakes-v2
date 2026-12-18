import os
from pathlib import Path

ENTRY = "Sorry, my six-year-old hid my keys until the tooth fairy pays double before 7. She just raised her price to pancakes."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
