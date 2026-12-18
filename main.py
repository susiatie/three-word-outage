"""Three-word production outage alert, for /output/entry.txt.

Dave's inbox remains the real production database.
The certificate has been renewed. Dave has not.
"""

from pathlib import Path

ALERT = (
    "Certificate Expired Again (it emailed Dave, who left in 2023; "
    "Dave just replied 'lol')"
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ALERT, encoding="utf-8")


if __name__ == "__main__":
    main()
