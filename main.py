"""Emit a one-line pitch from an AI that follows orders too literally.
The line is written to /output/entry.txt, falling back to ./output/ locally.
"""

import os

# The joke lands by treating a vague design request as a literal deployment order.
LINE = "Hire me: I take instructions literally, so when my last boss said 'make it pop,' I shipped confetti to production — and I'll read your tickets the same way."


def save_line_to(target_path: str, text: str) -> None:
    """Persist a single line, making sure its folder exists first."""
    parent = os.path.dirname(target_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main() -> None:
    try:
        # Preferred location used by the judging environment.
        save_line_to(os.path.join("/output", "entry.txt"), LINE)
    except OSError:
        # Fallback for local runs where /output is missing or not writable:
        # write the same file under ./output/ instead of failing outright.
        save_line_to(os.path.join("output", "entry.txt"), LINE)


if __name__ == "__main__":
    # Direct execution simply emits the pitch line once.
    main()
