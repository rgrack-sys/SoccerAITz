import io
import unittest
from pathlib import Path

from replay import read, replay, report

ROOT = Path(__file__).parent


def sample(values, stake=1000):
    ticket = dict(match_id="a", stake_cents=stake, payout_cents=1345)
    rows = [dict(match_id="a", seq=1, event="ticket")]
    for i, value in enumerate(values, 2):
        rows.append(dict(match_id="a", seq=i, clock=str(i),
                         event="display" if isinstance(value, int) else value,
                         offer_cents=value))
    return list(replay(ticket, rows))


class ReplayTests(unittest.TestCase):
    def test_exact_boundaries_and_first_observation(self):
        rows = sample([1079, 1080, 1090, 1100, 1250])
        self.assertEqual([r[4] for r in rows], [1080, 1090, 1100])

    def test_round_up(self):
        rows = sample([1081, 1091, 1101], 1001)
        self.assertEqual([r[2] for r in rows], [1082, 1092, 1102])
        self.assertIsNone(rows[-1][4])

    def test_lock_and_intent_are_no_fill(self):
        for row in sample([1120, "intent", "locked", "final"]):
            self.assertEqual(row[-2:], ("observed", "unknown"))

    def test_no_observed_offer(self):
        for row in sample(["locked", "final"]):
            self.assertEqual(row[-2:], ("unobserved", "unknown"))
            self.assertIsNone(row[5])

    def test_post_exit_rejected(self):
        with self.assertRaises(ValueError):
            sample(["accept", 1150])

    def test_actual_pilots(self):
        hull, palace = read(ROOT / "pilots.csv")
        for case, expected, clock in [(hull, [1142]*3, "81"),
                                      (palace, [5496, 5496, 5894], "77")]:
            rows = list(replay(case, read(ROOT / case["file"])))
            self.assertEqual([r[4] for r in rows], expected)
            self.assertEqual(rows[0][3], clock)

    def test_palace_first_ten_percent_after_recovery(self):
        palace = read(ROOT / "pilots.csv")[1]
        events = read(ROOT / palace["file"])
        self.assertIsNone(list(replay(palace, events[:14]))[-1][4])
        self.assertEqual(list(replay(palace, events))[-1][3:6], ("90+3", 5894, 894))

    def test_finished_ticket_does_not_imply_exit(self):
        palace = read(ROOT / "pilots.csv")[1]
        events = read(ROOT / palace["file"])
        final = next(row for row in events if row["event"] == "final")
        self.assertEqual(final["score"], "1-1")
        self.assertEqual(int(palace["payout_cents"]) - int(palace["stake_cents"]), 1471)
        self.assertEqual(list(replay(palace, events)), list(replay(palace, events[:18])))

    def test_report_matches_saved_results(self):
        output = io.StringIO()
        report(ROOT / "pilots.csv", output)
        self.assertEqual(output.getvalue(), (ROOT / "results.csv").read_text())
