"""The Printer Excuse Open. Writes the entry line to /output/entry.txt."""
import os
LINE = 'The printer works perfectly until you need it, when it senses fear, updates its firmware, and demands a sacrifice of cyan.'
def main() -> None:
    line = LINE.strip()  # single gated line
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
