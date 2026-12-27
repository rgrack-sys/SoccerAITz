"""Descriptive first-display replay. Amounts are integer USD cents."""
import csv
import sys
from pathlib import Path

TARGETS = (8, 9, 10)


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def replay(match, events):
    stake = int(match["stake_cents"])
    payout = int(match["payout_cents"])
    if stake <= 0 or payout < stake:
        raise ValueError("invalid ticket terms")
    offers = []
    opened = closed = False
    for seq, row in enumerate(events, 1):
        if row["match_id"] != match["match_id"] or int(row["seq"]) != seq:
            raise ValueError("mixed matches or missing/out-of-order rows")
        event = row["event"]
        if event == "ticket":
            if opened or closed:
                raise ValueError("duplicate or late ticket")
            opened = True
        if event in {"final", "accept", "credit"}:
            closed = True
        if event == "display":
            cents = int(row["offer_cents"])
            if not opened or closed or not 0 < cents <= payout:
                raise ValueError("invalid display")
            offers.append((row["clock"] or "unknown", cents))
    if not opened:
        raise ValueError("missing ticket")
    for percent in TARGETS:
        minimum = (stake * (100 + percent) + 99) // 100
        first = next(((clock, value) for clock, value in offers if value >= minimum), None)
        clock, value = first or ("", None)
        yield (match["match_id"], percent, minimum, clock, value,
               value - stake if first else None,
               "observed" if first else "unobserved", "unknown")


def report(manifest, stream):
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(("match_id", "target_pct", "minimum_cents", "first_clock",
                     "offer_cents", "quoted_profit_cents", "display", "delayed_exit"))
    seen = set()
    for match in read(manifest):
        if match["match_id"] in seen:
            raise ValueError("duplicate match")
        seen.add(match["match_id"])
        writer.writerows(replay(match, read(manifest.parent / match["file"])))


if __name__ == "__main__":
    report(Path(__file__).with_name("pilots.csv"), sys.stdout)
