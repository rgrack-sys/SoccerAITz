# TD-01 · Can a 10% cashout target beat holding?

[Paired 8%, 9% and 10% display replay and Palace–Arsenal case](palace-arsenal.md) · [Results](results.csv)

**Proposed protocol v1 · 26 December 2026 · No prospective results.** [Hull–Liverpool pilot](hull-liverpool.md) · [Pilot evidence](hull-liverpool.csv) · [Match register](matches.csv) · [Event log](events.csv) · [Working canon](../../../canonical/unified_soccer_simulator_working_canon_2026-12-12.md)

Test whether the first feasible full cashout at 110% of stake improves average net return versus both holding the same ticket and passing. Track how often a price appears, survives a delay and actually settles. A high target hit rate alone cannot establish profitability.

This is observational research. Default decision remains PASS. No new wagers, automatic execution, model changes or provider access are required or authorized by this protocol. Use authorized historical ticket records and prospective observations of independently opened positions. Ordinary market odds alone cannot reconstruct a personalized offer. Keep paper observations, replay results and actual receipts separate.

## 1. Freeze the cohort before kickoff

1. Commit a dated fixture manifest using matches.csv before each EPL round. Cover all scheduled fixtures in consecutive rounds from the first full round after adoption. Keep unobserved fixtures with a reason. Freeze the version, clock source, sportsbook, cadence and exclusions. Use kickoff UTC and fixture ID to order simultaneous games.
2. Screen once at the first synchronized snapshot from 68:00 through 69:59. Require 1–1, FanDuel full-match Under 3.5 including stoppage, available American odds −350 through −250 inclusive, eleven per side and no known pending goal, penalty or VAR review. Require score agreement, timestamps within five seconds and feeds no older than ten seconds. Record unknowns as unscreenable. These proposed bounds reflect the pilot and must be fixed before testing.
3. One observation per match. Keep the first eligible snapshot even if a better price appears. Record PASS and other decisions independently. For execution analysis require an independently confirmed, unboosted single with matching terms in that window. Record unpaired screens and reasons, including no ticket or no quote access. Report coverage of all screened fixtures and selection bias. Never generalize ticket-only findings to all eligible games.
4. Use the first 20 eligible fixtures to test collection. Exclude them from validation. Freeze revisions under a new version before the next cohort. Evaluate the next 100 eligible fixtures or 24 months after validation starts, whichever comes first. These are feasibility targets, with no guarantee of statistical power. No early stopping on profits. If coverage is thin, report inconclusive. Register another block before collecting more. Keep other scores, minutes, books, leagues and cushion sizes in separate studies.

## 2. Capture the full path

Use one matches.csv row per fixture and append events.csv rows in receipt order. Use anonymous IDs, UTC timestamps with seconds, integer cents in one currency, signed American prices and separate source and receipt times. Empty means unknown. Record the score, line, stake and gross payout from the ticket. Preserve private source references. Deduplicate by match and event ID. Retain repeated observations at distinct timestamps.

- At entry and every 15 seconds through full time where supported, capture the quote, action state, clock, score and source age. Also record every observed goal, review, reversal, card, substitution, lock, reopening, added-time announcement and whistle. Log gaps explicitly. Sparse manual screenshots support descriptive analysis only.
- Record team xG, shots, big chances, recent pressure and timestamped human observations with broadcast lag when available. Keep post-entry evidence out of entry features. Separate unavailability from a missing sample and a displayed amount from a usable action.
- Use events SCREEN, TICKET, DISPLAY, LOCK, REOPEN, GAP, MATCH, SUBMIT, REJECT, ACCEPT, CREDIT and FT. Link execution events by request ID. Record actual accepted amounts, receipt times, costs and credited amounts. A timeout remains unknown until reconciled. Never count a submission as a fill. After a real exit, continue match observations for hold settlement. Subsequent personalized quotes are censored.

## 3. Replay the same match under fixed policies

| Policy | Rule |
|---|---|
| PASS | Zero exposure and zero profit. |
| HOLD | Grade the final regulation score. Gross return equals ticket payout for 0–3 total goals, zero for 4+, stake for a verified void. |
| Target 10% | First observed actionable full offer at or above 1.10 × stake. Apply the delay and failure rules below. Otherwise hold. |
| Exploratory | Replay 5%, 15% and 20% separately on the same paths. No retrospective selection of the best threshold. |

For the primary paper replay, use the **next** 15-second scheduled sample after the trigger. Require two fresh actionable quotes meeting target, 15–20 seconds apart, with no intervening suspension, material match event or data gap. Use the later amount. A lower quote, lock, goal or review cancels the pending trigger. Resume on the next eligible quote after reconciliation. A goal at 1–1 leaves one goal to lose. A confirmed fourth goal loses. Keep adverse games, failed exits and paths with no offers. Stop on the first simulated exit or FT. No re-entry, hedging or partial exits. Compare zero and 30-second delays as sensitivity checks using equivalent evidence. Sampled availability is still only a proxy for execution.

For actual execution report only confirmed exits under the prespecified policy or reconciled fallback settlements. Document deviations separately in the enrolled cohort. If the record ends early or an unexplained gap could change the outcome, mark the policy result unknown. Show pessimistic and optimistic bounds across the full cohort using zero and full payout gross for unresolved paths. Never silently drop them or assume an unobserved offer was available. A recorded lock with continuous coverage is a known state. Apply documented book rules to voids and reversals. Keep unresolved settlement separate from a verified loss.

## 4. Score and decide

For each policy compute net return = (gross return − stake − incremental costs) / stake. PASS is defined as zero. Posted payouts and offers already include book pricing. Avoid charging the margin twice. Report equal-weight mean return per match, total net dollars, stake-weighted ROI, median, worst loss, chronological peak-to-trough drawdown in flat stake units and longest losing streak. Compare the target with HOLD using each match’s paired return difference. Keep real cash and simulated returns in separate tables.

Report counts from scheduled → screened → eligible → ticketed → displayed target → actionable target → delayed qualifying quote → submitted → confirmed → credited. Track replay and actual branches independently. Include no-hit and lock rates, offer-to-fill slippage, observation gaps, time to first observed break-even and target, downside before exit, goals before target, announced versus actual added time and the last observed offer. Report censored counts alongside timing summaries. Preserve ranges when only minute labels are known.

At the fixed endpoint, resample whole matchweeks with replacement 10,000 times (seed 20261226), preserving pairs. Report percentile 95% intervals for mean target return and target minus HOLD. Require at least 100 paired evaluable matches across 20 matchweeks for a positive research finding. Require both lower bounds above zero after costs, including the pessimistic missing-data check and the 30-second replay. For missing pairs use the least favorable possible target minus HOLD. Otherwise retain PASS and report uncertainty. Treat this as a screening gate. Confirm on a fresh chronological cohort with receipt-backed execution and owner review before changing any rule. A profitable hold with a worse target exit fails the superiority test.

## 5. Acceptance examples for the replay

For a $10 ticket returning $13.45, test these cases before analysis.

| Path | Expected outcome |
|---|---|
| $10.99 then $11.00 then $11.05 at 15-second intervals | Trigger at $11.00. Paper gross $11.05. No confirmed execution. |
| $11.20 then lock through FT, final 2–2 | No fill. Full $10 loss. |
| $11.20 then $10.90, no later trigger, final 2–1 | Fallback gross $13.45. |
| No target before fourth goal, final 3–1 | Full loss stays in denominator. |
| $11.10 then unexplained missing interval | Unknown replay, include bounds. |
| Submit then timeout | Reconcile once against receipt before grading. |
| Confirmed $11.10 exit then final 2–2 | Actual profit $1.10 before costs. Paired HOLD loses $10. |
| Hull pilot | Display threshold observed. Sparse evidence prevents a delayed fill claim. Excluded from validation. |
