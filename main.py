"""Write one bathroom-mirror sticky note to /output/entry.txt.

The note is fixed, so every run produces exactly the same bytes.
Standard library only; no input, no network, no randomness.
"""

import os
from pathlib import Path

NOTE = (
    "You left the seat up, I left you coffee: "
    "one of us is evolving, and the kettle says it's me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(NOTE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)
    print(NOTE)


if __name__ == "__main__":
    main()
