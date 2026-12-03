#!/usr/bin/env python3
"""Drama Queen Houseplant — writes one dramatic line to /output/entry.txt."""
import os

ENTRY = "I have survived nineteen days on spite and window light, and I have just named the dust bunny on my leaf as my next of kin."

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
