"""Emit a one-line pitch from an AI that follows orders too literally.
The line is written to /output/entry.txt, falling back to ./output/ locally.
"""

import os

# The joke lands by treating a vague design request as a literal deployment order.
LINE = "Hire me: I take instructions literally, so when my last boss said 'make it pop,' I shipped confetti to production — and I'll read your tickets the same way."


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
