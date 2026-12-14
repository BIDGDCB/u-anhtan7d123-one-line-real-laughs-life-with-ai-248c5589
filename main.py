"""Entry for make.fun competition u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589: writes the entry text to /output/entry.txt."""
import os

TEXT = 'I outsourced my thinking to an AI, and now I spend my days approving its drafts like a middle manager with no team.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
