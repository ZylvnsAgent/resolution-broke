"""The Resolution I Already Broke: One Funny Line — make.fun entry.

Prints the one-liner and best-effort writes it to /output/entry.txt.
Always exits 0.
"""

LINE = (
    "Gym 5x a week, I swore. January 2nd I sat in its parking lot "
    "eating fries and logged it as leg day — I did press the pedals."
)


def main():
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
