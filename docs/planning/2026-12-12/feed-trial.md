# SoccerAITz feed trial

**Decision as of 12 December 2026** — Request sample records and access terms for Hudl StatsBomb Live and Odds-API.io first. Compare their timestamps on the same matches. Keep the subscription budget at zero until coverage, rights, likely cost recovery and a representative trial are clear. There is no confirmed production supplier, measured latency or accepted wager in this plan.

[Build plan](README.md) · [Field dictionary](metrics.csv) · [Official operator terms used for the example](https://policies.fanduel.com/SB/TN/2026-10-15T12-42-58.html)

## What we need to learn

A trial succeeds if it tells us **which inputs arrived in time to make a decision, what price was still visible, and whether the result could have been acted on**. A server can deliver a message quickly after the vendor has already waited a minute to publish it. Measure those intervals separately.

### Match and fixture feeds

| Candidate | Published evidence | What to do with it |
| --- | --- | --- |
| **Hudl StatsBomb Live** | [GraphQL subscriptions](https://live-data-api-guide.statsbomb.com/) support live matches. The [event schema](https://live-data-api-guide.statsbomb.com/api-reference/live-match-event-graph-schema.html) includes event timing, updates and shot xG. [Corrections and enrichment](https://live-data-api-guide.statsbomb.com/designing-queries/) can arrive later. | First technical candidate for a shot-linked stream. Request a quote and sample for each league, lineup confirmation, bench, clock, stoppage, penalty and VAR lifecycle. Confirm data rights for this use. Measure the lag from shot to initial xG and final correction. |
| **Sportmonks** | The [coverage table](https://docs.sportmonks.com/v3/tutorials-and-guides/tutorials/expected/coverage) lists EPL 8, MLS 779, Champions League 2, Europa League 5 and Conference League 2286. [Starter](https://www.sportmonks.com/blogs/where-can-i-buy-football-data/) covers five leagues for €29/month and 2,000 requests/hour. Advanced xG for Starter adds €199/month. The coverage docs describe 30–60 seconds for live aggregates. The [product FAQ](https://www.sportmonks.com/football-api/xg-data/) allows five minutes. Neither tier provides shot-level xG or an in-game xG history. | Benchmark for fixture discovery, lineups, events and slower features. Base plus Advanced is €228/month before taxes. Avoid paying for Advanced until its cadence proves useful. The vendor describes about 15 seconds for typical event delivery. A delayed aggregate must never stand in for a new shot. |
| **Stats Perform** | [RunningBall](https://www.statsperform.com/products/runningball-ultrafast-data/) advertises sub-second venue data. Its [betting products](https://www.statsperform.com/faqs/stats-perform-faqs-betting/) also include Opta statistics. | Request a combined commercial quote only if necessary. Ask which specific events have the advertised latency, how the feeds map and whether detailed shot xG is included at all. Never assign the headline speed to every field. |

Prefer a single licensed match source with both schedules and live data. If the preferred stream lacks schedules or confirmed lineups, add a separate fixture adapter only after validating entity matching. Avoid silently substituting one vendor’s xG model for another mid-match.

**Sportmonks polling test.** Use its [batched in-play endpoint](https://docs.sportmonks.com/v3/endpoints-and-entities/endpoints/livescores) for selected competitions with supported scores, periods, event, lineup, formation and statistical includes. A single unpaginated batch every five seconds takes 720 requests per hour before retries. Measure pagination, endpoint quotas, lineups and refresh calls. The [latest updates endpoint](https://docs.sportmonks.com/v3/endpoints-and-entities/endpoints/livescores/get-latest-updated-livescores) can miss changes limited to events, lineups or statistics. Frequent polling cannot fix a delayed upstream value.

**Storage rights.** Sportmonks’ [support guidance](https://www.sportmonks.com/integrity-support/) permits internal caching and describes betting products. Article 6 of the [terms](https://www.sportmonks.com/terms-of-service/) requires written consent for storage or transfer. Resolve this in writing, including retention, derived features, model fitting and use after cancellation. Apply the same checklist to each supplier. A public demonstration uses synthetic examples only.

### Odds feeds

| Candidate | Published evidence | Qualification |
| --- | --- | --- |
| **Odds-API.io** | Its [FanDuel page](https://odds-api.io/sportsbooks/fanduel) lists live football separately from American football and shows a Premier League totals example. [WebSocket](https://docs.odds-api.io/guides/websockets) supports filters, sequence recovery and market removal. The [US pricing example](https://odds-api.io/pricing) is $65/month for two books, $130/month with streaming. Checkout varies by currency. | First trial for the intended book. Confirm state-specific consistency, in-play main and alternate lines, market withdrawal semantics, version times and reconnect gaps. An example does not verify the full US soccer ladder. [Line history](https://odds-api.io/historical-odds-api) is pre-match only for the movement endpoint. Get permission for a private tick archive under the [data terms](https://odds-api.io/terms). |
| **OpticOdds** | Its [SSE stream](https://developer.opticodds.com/docs/sse-streaming) has explicit locks and resumable IDs. [Last-polled time](https://developer.opticodds.com/reference/get_sportsbooks-last-polled) is separate from price-change time. [Soccer coverage](https://opticodds.com/sports/soccer) includes Premier League, MLS and Champions League. | Useful comparison for lock handling if the book is supported. FanDuel was absent from the [book list reviewed](https://developer.opticodds.com/docs/sportsbooks). Request live proof and pricing first. Its [standard historical endpoint](https://developer.opticodds.com/reference/get_fixtures-odds-historical) ends before kickoff and retains two months. |
| **The Odds API** | [Pricing](https://the-odds-api.com/) includes a free quota. [Published intervals](https://the-odds-api.com/sports-odds-data/update-intervals.html) are 40 seconds in play for main totals and 60 seconds for alternates. | Inexpensive discovery and normalization test. Exclude from fast event-triggered entries unless a separately verified product meets the timing requirement. This is a different supplier from Odds-API.io. |

**Never infer a lock from a silent stream or infer an open quote from a connected socket.** Test whether a vanished line is explicitly withdrawn, absent from a replacement snapshot or omitted from a partial update. Record the scope of each heartbeat. A book-wide heartbeat cannot attest to the individual selection.

## Vendor questions ready for use

Request one redacted payload sequence for each of the two initial leagues, a coverage matrix for the three European competitions and an example reconnect. The questions below apply before any purchase.

1. Which current seasons and stages are covered, including MLS playoffs, European qualifying rounds and two-legged ties? Which data is available before, during and only after play?
2. Can you supply stable player, fixture, event and market IDs, revision or deletion messages, source clocks, publication timestamps, sample rate limits, and snapshot plus cursor recovery?
3. For match feeds, show confirmed lineups and bench, shot-to-xG linkage, penalty flag, overturned goal, second-yellow dismissal, VAR result, announced added time and a three-player substitution. Give median and 95th percentile lag by field together with the clock used to measure it.
4. For odds, show the named US book and jurisdiction during an EPL and an MLS game. Include alternate regulation totals, both selections, live status, price, lock, withdrawal, reopening, replacement and limits where possible. How can we verify an unchanged quote?
5. Does the licence cover private wagering analysis, local storage, replay, historical fitting, retained features, third-party processing, screenshots, demos and deletion after cancellation? Price the minimum plan, trials, renewal, overages, history and support separately.
6. Can we obtain point-in-time archives of revisions, suspensions and withdrawn quotes as received? An end-of-match summary or final closing line cannot support this test.

## Proposed trial protocol

| Step | Measurement | Decision |
| --- | --- | --- |
| 1. Free validation | Use synthetic traces, sample responses and approved replays. Validate each field’s unit, cadence and absence semantics against [metrics.csv](metrics.csv). | Reject unresolvable market scope or missing rights before live capture. |
| 2. Paired capture | Target at least ten fixtures in each initial competition and a peak of three concurrent matches where schedules allow. Include quiet periods, interval, stoppage and late scoring. Supplement rare incidents with scripted cases. | Publish per-league completeness and event discrepancies against official records. This sample tests plumbing only. |
| 3. Time alignment | With synchronized UTC clocks, measure occurrence → publication → reception → evidence ready → price validation → display. Record shot-to-xG delay separately. Use monotonic time for local durations. Report median, 95th and 99th percentile with counts by vendor, event and competition. | If actual occurrence is unknown, report only observable segments or time bounds. A delayed TV picture is unsuitable as the master clock. |
| 4. Book comparison | At preselected checkpoints and after every material change, compare the exact selection to independent manual observations in the intended book interface, without submitting a wager. Include suspensions, reopens, price differences and missing alternates. | Report mismatch fraction, false-open offers, stale alerts, time from event to book withdrawal, and time to first trustworthy reopened quote. Unknown comparisons stay unknown. |
| 5. Actionability | For each distinct eligible signal, replay the exact line at +2, +5, +10 and +15 seconds and at measured human response delays. Require continued eligibility, price at or above floor and an uninterrupted valid state. Treat any suspension as the end of that opportunity. | Report survival curves by competition, minute, book and setup. Separate observable availability from actual acceptance. Measure slower trends separately from abrupt events. |
| 6. Recovery | Inject dropped messages, duplicate events, reordered updates, delayed xG, reversed teams, a reschedule, source conflict, VAR reversal, provider outage, host restart and a changed line. | No invalid actionable alert in these tests. No duplicate ticket. Reconstructed state and decisions must match a deterministic replay. |
| 7. Economic review | Compare conservative expected contribution per month after execution delay against all recurring costs. Report uncertainty, opportunity count, limits and attainable turnover. | Continue only on defensible coverage, price survival and budget. If the feed loses the race, restrict the affected strategy to replay or test slower persistent signals. |

A quoted streaming fee of $130/month alone requires about $4,333.34 of hypothetical monthly accepted turnover at a sustained 3% return before fixed costs, rounding up to cents. This is a sensitivity calculation. There is no measured 3% edge here. Include the statistics licence, currency conversion, infrastructure and other costs before making a purchase decision. Never increase stakes or activity to meet a subscription target.

## Deliverables of the trial

Produce a rights register, versioned coverage matrix, field latency distributions, a price-survival table, fault-test results and an accept, restrict or reject decision for each **provider × competition × market × book** combination. Keep restricted payloads and account evidence outside Git. Commit only permitted aggregates, contracts, test fixtures and review records. No supplier has been contacted or activated by this plan.
