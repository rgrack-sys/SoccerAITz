# SoccerAITz | From a watched fixture to a confirmed wager

**Proposed build plan · 12 December 2026**
[Field dictionary](metrics.csv) · [Feed trial, costs and vendor questions](feed-trial.md) · [Offline fixture board](fixture-board.html) · [Working canon](../../../canonical/unified_soccer_simulator_working_canon_2026-12-12.md)

**Goal** — Find positive expected value (EV) in live soccer totals, help the account holder take qualifying positions at acceptable prices, manage confirmed tickets and establish whether the process earns more than it costs. **PASS is a valid result.** Count only confirmed bets as financial exposure. A signal, a submission and a receipt are different events.

**First decision** — Can we obtain a trustworthy match update and a still-available price for the same market, early enough for the account holder to act? Test this before committing to recurring data costs. A profitable simulation with an unavailable quote cannot answer the question.

**Scope** — Start the daily board with the English Premier League (EPL) and Major League Soccer (MLS). Offer filters for the UEFA Champions League, Europa League and Conference League via a competition registry. Each profile earns live eligibility independently. Use regulation full-match combined Over/Under totals on half-goal lines 0.5 through 8.5. Extra-time-inclusive, period-only, team totals, integer and split lines, both teams to score and match winners remain separate extensions. Unqualified markets can appear as unavailable with a reason.

## 1. What the operator sees

Open the downloaded HTML file in a browser to try the synthetic watchlist. Select **Ashford Vale** and step through **Open price → Price moves → VAR review → Goal stands**. The example isolates the effect of price, withdrawal and a changed score. Select **Millwick** to see an existing ticket coexist with a PASS on a new entry. The exhibit uses fictional matches and assumed probabilities. It has no network, wagering or persistence.

| Screen | Operator workflow | Required behavior in the eventual service |
| --- | --- | --- |
| Daily fixtures | Pick date, local time zone, competitions and book. Check matches to watch. | Show kickoff, current state, confirmed lineup, feed quality and market availability separately. Preserve day and selections across refreshes, reschedules, restarts and daylight-saving changes. |
| Watchlist | Track several matches and bring the two most urgent to the top. | Prioritize open-ticket danger and invalidated signals, then currently actionable prices and setups near threshold. Do not manufacture a second candidate. |
| Match detail | Inspect goal math, event timeline, recent windows, match context and all available lines. | Show exact book, scope, time, score, additional goals, odds, fair price, probability, uncertainty, edge, EV, worst acceptable price, expiry, failure path and next trigger. Make stale values visibly unusable. |
| Alerts | Receive one material change on the dashboard or opted-in mobile channel. | Withdraw on lock, conflict, price loss or major event. Deduplicate unchanged messages. Timestamp send and view. A stale notification opens the current state. |
| Position journal | Choose skipped, missed, attempted or confirmed. Enter actual terms and cashout updates. | Preserve original call and operator override. Pin open positions until reconciled. Continue risk monitoring even when another competition is selected. |
| Review | Compare forecast, visible offer, acceptance, settlement and running costs. | Separate real, simulated, missed, rejected and overridden wagers. Replay the evidence that was available when each decision was made. |

A check starts or schedules **monitoring only**. Unchecking stops optional data subscriptions when no other watcher or open ticket depends on them. The operator can mute notifications independently. If a fixture is checked at 70′, recover a consistent current snapshot plus recent event history. Otherwise show *building recent window* and withhold signals that require it. A lightweight schedule refresh must not start paid live subscriptions for every fixture.

## 2. What the project history changes

| Evidence from earlier sessions | Required behavior and regression case |
| --- | --- |
| Early EPL and MLS analyses confused goals scored with additional goals needed. | Compute both sides first. At 1–0, Over 1.5 needs one more and Over 2.5 needs two. At 2–1, Under 5.5 tolerates two more. At 3–2, Over 4.5 has crossed the line. A reversal can change this before settlement. |
| Goal bursts and delayed screenshots erased entry windows. A sportsbook logout interrupted an exit. | Maintain continuous state, measure time to a usable price, expire signals and reconcile an uncertain submission before any repeat. A failed cashout leaves risk open. |
| World Cup, European cups and MLS elimination games had different incentives. | Configure group and aggregate stakes, draw acceptability, seeding, advancement, goal difference, extra time and settlement. Keep current-match score independent of aggregate. |
| Forest–City showed possession without new chances. Miami–San Diego raised the keeper-performance question. | Preserve recent xG, shots, on-target attempts, saves and box pressure by team. Grade visual notes separately. Avoid counting a shot, its save and its xG as three attempts. |
| Palace played short-handed. Charlotte–Orlando exposed the risk of a leader scoring alone. Hull–Ipswich changed after the break. | Recompute numerically unequal sides and one-sided failure paths. Revalidate after halftime and attacking substitution clusters. |
| Leeds–Ipswich had an xG revision without a new attempt. A discretionary hold later won. | Apply the correction to the original event. Record model guidance, human action and result separately. Do not award a hypothetical win to a PASS. |
| New England–Columbus reached 1–1 at the break. Reported combined xG went from 2.38 to 2.55 by 60′. | Two more goals were required for Over 3.5. Separate the penalty, woodwork and disallowed goal. Test the halftime reset and simulate extra time only on qualifying paths for an eligible market. A knockout label alone cannot establish chaos. |
| Chelsea–Leeds and Manchester United–Coventry raised rivalry and reputation questions. | Tag hypotheses prospectively. Actual lineups, bench and observed behavior take precedence. Keep unvalidated club-psychology and elite-team multipliers disabled. |
| The operator wanted to monitor two games, preserve overrides and demonstrate the architecture independently. | Rank attention, retain a reproducible evidence trail and build a separate demonstration from synthetic or permitted replay data. Do not expose the private ledger. |

These are design cases from available project conversations and documents. They require timestamp and result reconciliation before formal historical testing. The history does not establish profitability.

### Starting point in Git

- Inspected [main at 0262249](https://github.com/rgrack-sys/SoccerAITz/tree/02622491abfff6b4eb43cf787b70477a59b714a3), the [v4.3 state](../../../canonical/unified_soccer_v4_3_canonical_state.md), [skill](../../../skills/unified_soccer_simulator_v4_3_skill.md), [agent](../../../agents/socceraitz_agent_v4_3.md), [schema](../../../schemas/unified_soccer_simulator_v4_3_input_schema.json), earlier skill versions, original repository history, November handoff and December working canon. Main contains specifications. There is no live deployment or calibrated engine evidenced there.
- [Draft PR 2](https://github.com/rgrack-sys/SoccerAITz/pull/2) at [599846e](https://github.com/rgrack-sys/SoccerAITz/commit/599846e51bda6b86128088c02ccd4f253bc89919) contains pure Python goal math and intake documents. Re-ran its six test methods under Python 3.12.16 locally, including the 216-case matrix. All passed. It remains unmerged. Change the interface or add an explicit boundary so its WON / LOST crossing flags can never settle a ticket. Add reversal, clock and settlement tests. Cross-platform qualification, target-host verification, independent review and owner acceptance remain separate.
- The November handoff is now available for reconciliation. Preserve the incomplete Rule 28 wording, the global default PASS, the provisional psychological Rule 29 in [Issue 1](https://github.com/rgrack-sys/SoccerAITz/issues/1), and current-capability review in [Issue 3](https://github.com/rgrack-sys/SoccerAITz/issues/3). An authoritative standalone v4.4 has not been verified. Give each rule a stable ID. Resolve older 100-point versus ten-point confidence scales without mapping confidence to stake.
- The current JSON schema accepts missing prices and timestamps, loose statistics objects and simulation counts down to 1,000. Draft a versioned successor with separate fixture, event, quote, decision and ticket contracts. Maintain an adapter for old snapshots. A schema-valid observation can still fail eligibility.

## 3. Data acquisition and model inputs

**First paired trial** — Request Hudl StatsBomb Live events and Odds-API.io streaming totals for the same fixtures. Compare source reports to the intended book’s own interface. Sportmonks offers a fixture and aggregate-statistics benchmark. Test OpticOdds if the target book is confirmed. The [trial protocol](feed-trial.md) gives alternative sources, live xG limitations, commercial questions, cost arithmetic and exit tests. No provider has been selected or purchased.

The [126-field dictionary](metrics.csv) separates what we buy, what we calculate and what only the operator or book can confirm. Its categories are proposed engineering requirements. They do not change the betting rules.

| Use | What belongs here | Missing-data behavior |
| --- | --- | --- |
| Gate | Fixture identity, timing and provenance, official score, phase, reviews, XI, bench, active players, red cards, substitutions, book, period, line, side, scope, price and status | Require applicable evidence for entry. Explicitly distinguish no event, unknown, not applicable and unavailable. Allow observation even when blocked. |
| Model | Team and shot expected goals (xG), penalty component, shot location and outcomes, big chances, keeper saves, team strength, tactical changes, rest, absences and incentives | Each calibrated feature set declares its requirements. A missing required input blocks that model. A reduced model needs its own validation. |
| Context | Corners, box entries, field tilt, dangerous attacks, possession, passing, fouls, free kicks, transitions, press, crowd, weather and timed visual notes | Explain gaps. Avoid treating raw volume or a subjective observation as a standalone trigger. |
| Derived | Effective time, goal cushion, quality, pressure, trend, persistence, chaos, remaining-goal distribution, probabilities, edge, EV, price floor and line ranking | Pin every output to the exact data versions, clock and rules. Expire it if its supporting state changes. |
| Ticket and audit | Accepted terms, exposure, cashout or hedge, execution delay, user action, result, data costs and calibration | Never infer acceptance from a signal. Keep personal records private. |
| Disabled | Psychological context, unverified elite switches, automatic knockout chaos | Research only. No production coefficient or implied advantage. |

## 4. How the streams stay synchronized

Use a portable Python service on the planned Linux host, with a private PostgreSQL event journal, a small browser dashboard and a server-pushed update channel. Store permitted event revisions, quotes, model runs, alerts, operator actions and reconciliations as separate records linked by fixture and decision ID. Start with one deployable service and replaceable data adapters. The service must keep running when chat is closed. ChatGPT can query a versioned decision or explain an alert. It sits outside the path between the live message and the calculation.

1. **Discover and map.** Load schedules in UTC and resolve league, season, stage, kickoff, ordered team IDs and provider IDs to one fixture. Quarantine ambiguous names, home/away reversals, reschedules and reissued IDs. Key a quote by fixture, operator, jurisdiction, period, scope, market type, line and side.
2. **Record what was known.** Store event or match time, publication, receipt, revision, decision and display times, source sequence and clock precision. Keep raw records only where licensed. Record the difference between a price changing and the book positively rechecking a selection. A clock minute alone cannot synchronize two feeds.
3. **Reconstruct state.** Apply a single ordered history per fixture. Deduplicate source IDs and versions. Append corrections and reversals, rebuild affected features and preserve earlier decisions as seen. Link late xG to the original attempt. Preserve footage delay and conflicts as metadata.
4. **Validate as of decision time.** Use only messages already received. Match the newest trustworthy state with the latest active exact quote that is still verified for that state. A material event, contradictory score, sequence gap, review, suspension or stale source cancels previous eligibility immediately, whichever stream moves first. Never pair an old quote with a new goal. Require affirmative refresh or reopening evidence after a reset.
5. **Recompute and publish atomically.** Bind the forecast to its state version and time horizon. Revalue the entire offered ladder on price changes. Before presenting a result, recheck state, clock, quote revision, expiry and risk limits. Discard obsolete calculations. A scheduled expiry withdraws alerts even when feeds go silent.
6. **Recover.** Resume from the last valid cursor or fetch fresh snapshots and recent history. Reconcile pending goals and unresolved tickets before re-enabling decisions. Suppress duplicate alerts and financial records. Keep visible warnings on pinned positions during outages.

Set per-field age, acceptable cross-feed skew and alert lifetime from measured timing and quote survival by competition. Until those limits are established, keep live eligibility off. For the first internal performance test, target a 95th percentile below one second from the last required validated input to the dashboard with three simultaneous fixtures and a standard simulation. Measure vendor and human delays separately. This target has yet to be measured.

## 5. How value becomes a signal

**Goal math comes first.** For confirmed total G and a half-goal line L still above G, the threshold is floor(L − G) + 1. Over wins at or above that many additional goals. Under wins below it. Neither side pushes. When G already exceeds L, mark the threshold crossed and await official resolution.

**Rebuild the current match.** Compare the last five and ten playing minutes with prior windows, track exposure and reset after a goal. Separate pressure level, direction, persistence, match style and chaos. A one-goal-vulnerable Under needs immediate reassessment and roughly 2–5 minutes of fresh post-goal evidence when practical. Recheck during 50′–60′ after halftime. Increase clock sensitivity after 70′. Include further interruptions during stoppage even beyond the announced minimum.

- Re-evaluate on goals, reversals, red cards, penalties, video assistant referee (VAR) events, goalkeeper injuries, multiple substitutions, formation changes, chance clusters, strong xG changes, pressure reversals, changed added time, potential extra time, large price moves, ladder changes, stale or conflicting data.
- Schedule halftime, 60′ with an open ticket, 70′, 80′, 85′, stoppage start and each extra-time start where applicable. Recompute without automatically exiting. Notify only when the decision, risk, data validity or best opportunity materially changes.
- Fit competition and team scoring rates using information available before the match, actual lineups and live changes. Model each team separately. Test a simple time- and score-conditioned baseline against versions adding quality, pressure and state transitions. Simulated goals must change the subsequent score and incentives. A large disagreement with the book calls for checks on data, settlement scope and missing tactical variables. Keep the evaluated live offer out of the independent forecast. If a model uses pregame prices, freeze them and measure their contribution separately.
- Run seeded Monte Carlo after match assessment. Require at least 25,000 paths, normally 50,000 and 100,000 when useful. Calculate P(0), P(1), P(2), P(3+) additional goals for display. Retain the full counts so that 4+, 5+ and higher thresholds are priced exactly. Keep sampling error separate from uncertainty in the scoring model. Unavailable or uncalibrated estimates yield PASS for live entry.

### Price calculation for binary totals

Let d be the offered decimal return including stake and p the calibrated probability of winning. For American odds A, d = 1 + A/100 for positive A, or 1 + 100/abs(A) for negative A.

| Quantity | Calculation |
| --- | --- |
| Offered break-even probability q | 1 / d |
| No-vig comparison for a paired market | q for one side divided by the sum of Over and Under q at the same line, scope, book and state |
| Fair decimal return | 1 / p |
| Edge in percentage points | 100 × (p − q) |
| Expected profit per unit | p × d − 1 |
| Proposed conservative screen | Require p_low × d − 1 − c > h. Here p_low is a validated lower probability estimate, c represents incremental costs per unit and h is an approved safety margin. |
| Price limit for that screen | Require d strictly above (1 + c + h) / p_low. Round to the next admissible favorable tick. Withhold the entry if the policy is unset. |

Use the offered price for actual expected profit. Vig is already in that price. Avoid subtracting it again. Recompute using any revised terms. Use a delay-adjusted price or a separate slippage charge, never both for the same loss. A no-vig estimate is a benchmark, never a substitute for an available price.

**Synthetic example** — At 1–1 an Under 3.5 wins with zero or one additional goal. Suppose their probabilities are 24% and 40%. Then p = 64%. At −150, break-even is 60%, the edge is +4.0 percentage points and expected profit is +6.67% of stake. At −200, break-even is 66.67% and EV is −4.00%. The forecast stayed fixed. A later goal to 2–1 leaves zero additional goals allowed and invalidates both old offers. This illustrates the arithmetic only.

Rank the best available line, an alternative and no play, allowing only one primary recommendation per decision. **BET** requires current evidence, calibrated support, an acceptable quote and an approved risk policy. **LEAN** is observation only. **PASS** is the default. Market movement can remove value immediately. Never use a high probability or the operator’s desire for action to substitute for a positive, realizable edge.

## 6. Completing the wager and managing the ticket

FanDuel in Tennessee is a working example from past use. Keep book and jurisdiction configurable. For this example, [FanDuel Tennessee terms](https://policies.fanduel.com/SB/TN/2026-10-15T12-42-58.html) require manual wagering through the operator’s own interface and prohibit automated placement. Confirm eligibility, current terms, approved events and physical location under [Tennessee regulator guidance](https://www.tn.gov/swac/about/faqs.html) and [event rules](https://www.tn.gov/swac/events.html). In these book rules, regulation includes stoppage. Including extra time adds the actual extra periods and excludes the shootout.

1. Present a short-lived decision with the exact selection, score, settlement scope, price limit, rationale, risk and timestamp. Show projected exposure and a mandatory oversize warning. Enforce preapproved per-ticket, correlated-fixture, simultaneous and daily limits, loss stops and a pause control. No Martingale or loss chasing. Stake sizing remains open.
2. The account holder independently checks the live book, reviews any price change and submits manually if still eligible. An unavailable or inferior quote is a missed opportunity. Do not store sportsbook credentials or automate its interface.
3. Record the original signal, operator-visible price, submission time and actual receipt. Distinguish skipped, attempted, declined, expired, unknown and accepted. An uncertain outcome blocks a duplicate attempt until reconciled. Record an accepted ticket even if the price moved against the thesis. Preserve any override reason before the result.
4. Assess the existing position independently. For binary gross payout R and current cashout C, compare expected holding proceeds p × R against C and the remaining upside R − C. A hedge requires an available opposing price and a better payoff tradeoff after costs. No valid quote means the exit is unavailable. Record partial closures and residual exposure. Mark unresolved management evidence visibly without treating an entry PASS as an instruction to exit.
5. Reconcile the book’s settlement, voids and later adjustments against the receipt. Only confirmed cashout closes the corresponding amount. Keep actual net profit separate from hypothetical alternatives. Future direct execution would require a different expressly supported route, operator permission and a separately approved execution policy.

## 7. Delivery sequence and exit tests

| Order | Deliverable | Completion evidence |
| --- | --- | --- |
| 0 · Reconcile and qualify sources in parallel | Engineering reviews draft PR 2, attaches the recovered handoff, documents discrepancies and isolates threshold crossing. The owner evaluates vendor terms and quotes using the trial questionnaire. | Reviewable decisions and exact test results. Written permission for the intended trial and retention, or synthetic input only. |
| 1 · Prove one complete replay | One EPL fixture, regulation Over and Under 3.5, versioned events, decimal and American odds, vig, EV, cashout, correction handling and a decision journal. | Replay 1–1 → price change → pending VAR → goal or reversal → fresh quote. Invalid quote always withdrawn. Identical input and seed reproduce the result. No real-money path. |
| 2 · Collect paired feeds and operate the board | Add daily EPL and MLS fixtures, checkboxes, state recovery, league filters, watch ranking, private storage and approved feed adapters. Test one competition end to end before trusting the second. | Run the [timing trial](feed-trial.md), verify exact book scope, reconnect and resubscribe after failure. Show live data status and PASS where blocked. |
| 3 · Fit and test the model | Acquire licensed point-in-time training and price data or build an archive prospectively. Train by time, test both competitions separately and value the full ladder. | Frozen model, time-forward holdout report, comparisons with baseline and market, uncertainty, enforceable thresholds and independent review. No leak from final statistics. |
| 4 · Shadow the complete workflow | Run continuously with alerts and hypothetical tickets only. Simulate operator delays, repricing, failed submissions, cashout gaps and correlated exposure. | Compare distinct alerts, surviving prices, misses and costs. Demonstrate restart, alert cancellation, replay and reproducibility on the target host. Require independent review and owner approval before real use. |
| 5 · Human execution and reconciliation | Enable qualified competitions only after risk limits and terms are approved. The operator places wagers manually and records actual results. | Every actual bet reconciles to a receipt or an explicit exception. Halt new signals on data failure, exhausted limits, drift or failed reconciliation. |
| 6 · Expand independently | Add each UEFA competition, stage rules and settlement profiles. Separate the real operating service from a demonstration using synthetic replays. | Repeat mapping, scope, data, latency, calibration, shadow and cost checks. No transfer of EPL rates into another league without testing. |

### How to judge the result

- **Collect an unbiased sample.** Record all eligible decision points within a predeclared sample of matches, including quiet spells, skipped opportunities and PASS. Keep a separate coverage sample outside hand-picked fixtures where licence and budget allow. Log selection times. Count one price window once. Do not count successive alerts or adjacent lines as independent bets.
- **Validate forecasts.** Split by date and keep whole fixtures together. Freeze training, feature revisions, price thresholds and strategy choices before testing. Compare probability calibration, Brier score, log loss and multi-goal tails by league, score, clock band, cards and market. Benchmark against simpler models and simultaneous no-vig prices. Preserve an untouched final period.
- **Validate execution.** Measure time to display, quote survival, observed vs accepted price, misses, rejections and overrides. Use fixture- or matchday-clustered uncertainty intervals. Promote only where the lower confidence bound for realizable net return supports the agreed hurdle, with sufficient independent observations. A small feed trial cannot qualify a betting strategy.
- **Validate economics.** Track forecast EV at the actual accepted terms, realized net return on stakes, drawdown, exposure, total credited returns less all stakes, charges and subscriptions. Maintain separate scorecards for forecasting, entry selection, hold/exit choices, execution and human overrides. A winning speculative ticket never changes the archived model decision.
- **Operate reliably.** Version adapters, models and rules. Protect secrets, receipts and private event data outside the public repository. Test permissions, budget alarms, backups, restart recovery and a global pause. Record runtime identity and commit on Hugo-1 before claiming deployment. Follow [project standards](https://github.com/rgrack-sys/project-bootstrap/blob/main/standards/project-standard-v0.4.md) for component inventory, glossary, Windows and Linux qualification, independent Critic review and explicit owner acceptance.

### Glossary

- **Price survival** is the share of distinct eligible offers still valid after a specified delay. A worse price below the permitted return ends the opportunity even if the match is unchanged.
- **As-of replay** reconstructs only what the system had received by a chosen instant, including any errors still uncorrected at that instant.
- **Shadow mode** records what the system would have recommended and estimates price survival without placing a wager.
- **Settlement** is the operator’s recorded disposition of a ticket. A confirmed goal only changes the mathematical state.
- **Calibration** measures whether predicted probabilities match observed frequencies in comparable held-out cases.
- **No-vig probability** is an estimate after removing the sportsbook margin from matched prices. The actual quoted return determines break-even.

**Immediate work package** — Resolve the draft goal-math boundary and build the synthetic trace in step 1 while seeking the vendor evidence in step 0. The earliest useful decision is whether any trustworthy price survives the observed delay. If it does not, preserve the replay tool, drop the affected live approach and avoid the recurring spend.
