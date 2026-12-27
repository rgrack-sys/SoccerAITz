# TD-002 · Crystal Palace v Arsenal · 27 December 2026

[Protocol](README.md) · [Evidence](palace-arsenal.csv) · [Hull pilot](hull-liverpool.md) · [Six replay results](results.csv)

At 77′ the displayed $54.96 exceeded both lower thresholds. The next captured offer at 82′ was $35.89. The offer fell $19.07 across the equalizer. Neither amount establishes a realized return.

## Final result and process review

**Final 1–1.** Under 2.5 won at full time. The $64.71 payout on $50 yielded $14.71 profit (+29.42%). The balance increase matches the payout exactly. The screenshot marks the match Finished under Open, so credit is corroborated by the balance without a separate settlement receipt.

The user preferred exiting at 10% despite the winning hold. A strict $55 floor excludes $54.96 at 77′. The first documented qualifying offer was $58.94 at 90+3′. Holding paid $5.77 more than accepting that quote would have paid, but another goal would have lost the stake. No exit occurred. Whether the quote survived the required delay remains unknown. Keep 10% as the primary experimental threshold and evaluate 8% and 9% separately. This result alone cannot rank the strategies.

## Decision record

The halftime model decision was PASS. The user independently entered a $50 FanDuel full-match Under 2.5 at −340 with $64.71 gross payout. At 0–0 the third additional goal would lose the ticket. At 0–1 two more would lose it. At 1–1 one more would lose it.

| Clock | Score | Display | Return if accepted |
|---|---|---:|---:|
| HT | 0–0 | $45.28 | −9.44% |
| 70′ | 0–1 | $47.55 | −4.90% |
| 73′ | 0–1 | $51.24 | +2.48% |
| 75′ | 0–1 | $52.26 | +4.52% |
| 77′ | 0–1 | $54.96 | +9.92% |
| 82′ | 1–1 | $35.89 | −28.22% |
| 90′ | 1–1 | $50.70 | +1.40% |
| 90+3′ | 1–1 | $58.94 | +17.88% |
| 90+4′ | 1–1 | Unavailable | — |

At 90+4′ the ticket remained open. Both the preceding $58.94 display and this lock show 3:51 on the phone. Minute labels cannot establish how long the offer was actionable or why it disappeared. Both pilots now show a stoppage-time lock following an above-target display. Neither documents a rejected submission.

At 73′ the observer believed Arsenal could protect the lead and Palace threatened little. Between 72:48 and 80:26 Arsenal added 0.53 xG and two big chances. Palace equalized while its displayed xG stayed at 0.31. The snapshots cannot isolate the timing of those chances, the cause of the equalizer or the book’s pricing rationale.

The user reported intending to exit shortly before the equalizer. No submission, rejection or acceptance was documented. There is no evidence the user deliberately waited for four cents. The user later reported holding due to distraction. Classify this as an unintentional hold, separate from a deliberate HOLD, a rejected request or a sportsbook lock. The exact period of distraction is unknown.

The 90′ offer recovered $14.81 from 82′ and remained $4.26 below the 77′ offer. The ticket was open. The separate 90+0:48 stats show 1–1 and 0.44 vs 1.49 xG. The clocks cannot be synchronized to the second.

## Paired pilot replay

Every threshold uses the first qualifying display in evidence order, with the required amount rounded up to a whole cent. The amount shown can exceed the threshold. A missing observation says nothing about offers between screenshots.

| Pilot | 8% minimum | 9% minimum | 10% minimum | First observed qualifying display |
|---|---:|---:|---:|---|
| Hull–Liverpool, $10 Under 3.5 | $10.80 | $10.90 | $11.00 | All three at 81′ for $11.42 (+14.20%) |
| Palace–Arsenal, $50 Under 2.5 | $54.00 | $54.50 | $55.00 | 8% and 9% at 77′ for $54.96 (+9.92%). 10% at 90+3′ for $58.94 (+17.88%) |

All three targets appeared in both pilots. For Palace the first recorded 10% quote came about 16 match minutes after the lower targets and was $3.98 higher. In between, the offer fell $19.07 to the lowest observed after 77′. The actual crossing time is unknown. At 90+3:37 shots and xG were unchanged from 90+0:48. The observer described the exercise as experimental at this point. No exit is confirmed.

The same offer satisfied 8% and 9% in both games. On a $50 stake, an offer from $54.00 through $54.49 would distinguish them if observed before either policy exited. The two matches had different entry windows, scores and lines. Both are retrospective pilots excluded from validation. Neither provides paired actionable samples 15–20 seconds apart. All six delayed outcomes are unknown. Hull finished 1–1 by user report, which implies $13.45 gross for holding under ordinary settlement. Credit is unverified.

## Repeat the comparison

From this directory run `python3 replay.py` and `python3 -m unittest -v test_replay`. Append one row per independent Under ticket to [pilots.csv](pilots.csv) with its ordered evidence file in the same format. Use positive integer cents and unique IDs. Keep private receipts outside the public repository. The script measures displayed thresholds only. Delayed execution is explicitly unknown for this sparse format.

For prospective testing retain TD-01’s 10% primary target and replay 8% and 9% as prespecified secondary comparisons on each identical eligible path. Keep halftime 0–0 Under 2.5 in a separate cohort with its own frozen entry criteria. Apply the protocol’s same delay, cancellation, hold fallback, costs, missing-data bounds and PASS baseline to each target. Record consecutive fresh offers every 15 seconds, including locks and event changes. Compare paired net returns and count matches where the first eligible quotes differ. Preserve failed attempts and stop using personalized offers after accepted exits. Require fresh validation before changing policy. No live execution or canon changes.
