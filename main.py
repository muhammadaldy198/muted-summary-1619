import os
# One small betrayal, filed exactly as the app filed it.

LINE = "The meeting app muted my whole presentation, transcribed 'you're on mute,' and emailed that as the summary."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
