"""Write a one-line excuse to /output/entry.txt."""

import os

ENTRY = "I did remember — I took Marcus from accounting to lunch, sang, paid; he cried and now calls me every Sunday."


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
