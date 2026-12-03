#!/usr/bin/env python3
"""Drama Queen Houseplant — writes one dramatic line to /output/entry.txt."""
import os

ENTRY = "I have survived nineteen days on spite and window light, and I have just named the dust bunny on my leaf as my next of kin."

def main() -> None:
    # Validation gate: the entry must be one non-blank line, 1-140 chars.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(ENTRY)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
