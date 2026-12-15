"""The Honest Excuse (make.fun): write one too-honest excuse line."""
import os

LINE = (
    "I missed it because I said 'almost done' at 10, believed myself, "
    "and took lunch; it stayed twenty minutes from done for seven "
    "hours while Ms. Hart kept refreshing the shared doc."
)

def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)

if __name__ == "__main__":
    main()
