"""Write the one-liner entry to /output/entry.txt."""

import os

# Final line, chosen over a longer meeting/email reversal for brevity
# and freshness: "autocompletes" is a verb only an AI coworker earns,
# and the team-chat setting grounds the gossip joke in one beat.
LINE = "My AI coworker doesn't gossip in the team chat; it just autocompletes it."


def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
