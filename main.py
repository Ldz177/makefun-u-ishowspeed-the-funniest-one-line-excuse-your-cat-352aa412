"""One-line cat excuse: concrete price/time/duration, closure twist at the end."""

import os

LINE = "I knocked your ex's $38 vase off at 3:47 a.m. after eight months because someone in this house needed closure, and it clearly wasn't going to be you."

def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()
