"""One-line excuse for forgetting to reply, written to entry.txt at runtime."""
import os

LINE = "I did reply — in my head, three days ago, with a really thoughtful answer. My thumbs just never got the memo."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
