"""Explain a modern job to Grandma in one line."""

import os
from pathlib import Path

LINE = (
    "Grandma, companies pay me to smile and argue politely with strangers "
    "online all day so their shop looks friendly at the market."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
