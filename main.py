import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MESSAGE = "It's 3 PM. Your mug here. Empty since noon. Refill me. Also the water glasses judge me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = MESSAGE.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()