"""Cron job confession: every minute instead of every month."""
import os

CONFESSION = (
    "In my defense, * * * * * looked like five tiny stars for doing the job "
    "really well, not 'every minute forever.'"
)


def main():
    assert 1 <= len(CONFESSION) <= 140
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
