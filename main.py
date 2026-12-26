"""Write the entry text."""
import os

TEXT = "Those dots vanished, so I ate the last spring roll I was saving for you — if that was 'never mind,' it cost you dinner."
assert 1 <= len(TEXT) <= 140

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
