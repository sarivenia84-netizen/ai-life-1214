"""Publish the one-line competition entry to the designated output location."""

from pathlib import Path

ENTRY_LINE = "I told my AI to remind me to call mom. It scheduled the reminder, drafted the apology, and pre-forgave me for forgetting."


def main() -> None:
    """Write and print the competition entry."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
