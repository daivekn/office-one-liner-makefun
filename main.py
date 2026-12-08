import os

JOKE = (
    "I unjammed the office printer once, in front of witnesses, and became "
    "Head of Printers \u2014 no raise, just coworkers arriving at my desk "
    "holding warm paper like offerings."
)

def main():
    joke = JOKE.strip()
    assert 1 <= len(joke) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(joke + "\n")

if __name__ == "__main__":
    main()
