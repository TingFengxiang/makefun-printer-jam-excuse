text = "I jammed on page 2 of your visa form because page 1 called my cyan 'low' for the ninth month, and I wanted you to feel a deadline panic too."
import os


def main() -> None:
    """Write the judged one-liner to /output/entry.txt and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
