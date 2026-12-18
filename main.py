# Three-word production outage alert plus a parenthetical reason.
# Dave's inbox remains the real production database.
from pathlib import Path

ALERT_WORDS = ["Certificate", "Expired", "Again"]
REASON = "it emailed Dave, who left in 2023; Dave just replied 'lol'"


def compose():
    return " ".join(ALERT_WORDS) + f" ({REASON})"


if __name__ == "__main__":
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(compose(), encoding="utf-8")
