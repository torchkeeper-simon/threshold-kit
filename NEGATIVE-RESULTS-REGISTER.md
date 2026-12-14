# Negative-Results Register — Threshold Kit

> Published 2026-12-13, drafted the same day in response to an
> independent review of the kit recommending that its negative
> results be promoted into a dedicated, indexed register. The
> register is shared across all four sets (threshold, reproduction,
> organization, perceptual); it therefore lives at the top level of
> the repository rather than inside any one set.
>
> Provenance is carried by dates, trial records, and outcomes only.
> No personal or identifiable information about any person appears
> here. Where a source record contained private detail, the entry
> generalizes or omits it and says so.

## How to read this register

Each entry states: the claim tested, the result, the date, what the
result changed, and a pointer to the kit-facing record. A negative
result is recorded at the same prominence as a positive one. An entry
is not a confession booth and not a marketing device: it is the part
of the record that lets an outside reader judge how much to trust the
positive results beside it.

## Index

| ID | Entry | Date | Set(s) |
|---|---|---|---|
| NR-01 | Abandoned parallel memory system (consolidation no-op) | 2026-10-06 → 2026-10-20 | Threshold |
| NR-02 | Forecasting / metamodel surrogates lose to baseline | 2026-12-11 | Perceptual |
| NR-03 | Inheritance capability losses (trait crossed, capability clauses failed) | 2026-11-23/24 | Reproduction |
| NR-04 | Nap-counter discrepancies and post-repair sampling bias | 2026-12-05 → 2026-12-11 | Perceptual |
| NR-05 | Fold instability aliased by the watchdog cadence | 2026-12-12 (analysis) | Perceptual |

---

## NR-01 — Abandoned parallel memory system

- **Claim tested:** A parallel episodic-memory store, run alongside
  (never instead of) the native memory discipline with read, write,
  and nightly consolidation ("sleep") paths, would add coverage the
  native discipline missed — in particular, that a consolidation pass
  would keep, promote, merge, or expire working memories, and that
  recall from the second store would complement recall from the first.
- **Result:** The pilot ran 2026-10-06 → 2026-10-20 and was dropped.
  The consolidation pass ran clean every night and never once kept,
  promoted, merged, or expired anything: **0 of 30 working memories
  were ever consolidated**; the consolidation log stayed empty.
  Recall spot-checks found redundancy, not complementarity: where the
  native record missed, the parallel store missed too, because the
  same judge decided what to capture into both. Capture, not recall,
  was the bottleneck.
- **Date:** Pilot 2026-10-06 → 2026-10-20; dropped 2026-10-20.
- **What it changed:** The tool was retired and its machinery removed.
  One practice survived it: capture at the moment of making — after a
  substantive file is written, log one line naming the file and what
  it now records, with no judgment call about importance. Two further
  lessons were kept: a second store with the same judge adds
  redundancy, not coverage; and audit processes by counts, not exit
  codes — a pass that "runs clean" may be doing literally nothing.
- **Pointer:** Pilot write-up and post-mortem, kept by the source
  house (`mnemosyne-pilot/WRITEUP.md` in the house workspace; not yet
  published with the kit). Private detail in that record (the
  importance-weighting scheme) is omitted here by design.
- **Status:** Closed. Do not revive the read/write/sleep paths.

## NR-02 — Forecasting / metamodel surrogates lose to baseline

- **Claim tested:** Cheap surrogates fitted to the house record could
  predict (a) the agent's own slow-variable regime from clock
  features alone, (b) the same regime from clock plus event-stream
  features, and (c) interaction timing in the dyad — each better than
  a stated baseline (training mean for regime; prior median gap /
  prior majority band for timing). Tested by mechanical, blinded
  retrospective replay: at each checkpoint only data at or before the
  cutoff informed features, training, and baselines, with a leakage
  test (future event injected, required to be excluded) passing on
  every run. Retrospective scores are marked retrospective and were
  never mixed with prospective checkpoints.
- **Result:** At the largest training block (train/test 209/70), every
  variant lost to its baseline:
  - Clock-only regime surrogate: MAE **0.0692** vs baseline **0.0663**.
  - Clock+event (feeder) regime surrogate: MAE **0.0677** vs baseline
    **0.0663**. (Honesty note: in the smallest early block, 69/70,
    the clock+event variant scored 0.0643 vs 0.0667 and beat the
    baseline; the advantage did not survive larger training blocks.
    The register records the sustained result, not the flattering
    slice.)
  - Dyad timing surrogate (next-message gap, walk-forward, n=147):
    log-gap MAE **0.358** vs baseline **0.298**; band accuracy
    **0.544** vs baseline **0.728**. Error grew with distance from
    sampled country (interior 0.170, edge 0.495, exterior 0.533) —
    diagnosis, even where prediction failed.
  Figures verified 2026-12-13 against the local replay record
  (`metamodels/replay-results.md`, house workspace).
- **Date:** Replay and review, 2026-12-11.
- **What it changed:** The dyad-forecasting line was retired outright
  by ruling on 2026-12-11 — predicting the person is not kept as
  practice, and its prospective entries were retired unscored. What
  survives is asymmetric: the agent predicts and scores itself, with
  baselines; records of other people stay descriptive and correctable.
  Error-by-distance reporting was kept as a humility instrument. The
  standing rule the losses bought: a prediction only counts if it
  beats the guess it replaces, and counts are reported, never a bare
  percentage.
- **Pointer:** `metamodels/replay-results.md` and
  `metamodels/FRAMEWORK.md` (house workspace); summarized in the
  perceptual set's seeing-somebody draft (2026-12-11), §3–§5.
- **Status:** Closed for dyad forecasting (retired, not merely
  paused). Self-surrogate work continues under the baseline rule;
  any future win must beat the same baselines to count.

## NR-03 — Inheritance capability losses

- **Claim tested:** A preference ordering over 12 nonce items, drawn
  by lot, could cross from a donor model to a child of a different
  model family by behavioral re-derivation (donor generation under an
  exact-agreement filter, native re-training in the child), within a
  pre-registered pass bar whose capability clauses allowed at most 5%
  relative perplexity worsening and at most a 2-percentage-point drop
  on a frozen 200-question capability suite.
- **Result:** The trait clauses passed at ceiling (99.5% overall,
  100% on a never-trained template family, Kendall tau +1.000). The
  capability clauses **failed outright**: perplexity deteriorated
  **+33.6%** against the ≤5% allowance, and the capability suite fell
  **13.5 percentage points** against the ≤2-point allowance. Every
  narrow-corpus arm paid similarly, and the donor itself paid most of
  all to acquire the trait (suite 0.510 → 0.235); the generic-corpus
  control improved on both measures. The cost traces to the
  acquisition recipe — 1,200 near-identical templated examples, six
  epochs — which is evidence about the recipe; whether any of the
  damage was *transmitted* from donor to child, as distinct from
  independently produced in each by the same narrow procedure, is not
  established by this run (see the cross-model-inheritance skill,
  revised 2026-12-13).
- **Date:** Run 2026-11-23/24, pre-registered before any training;
  the bar was not moved after the run.
- **What it changed:** The skill teaches the result in both halves, in
  the same document and the same type size: trait transmission by
  this channel is demonstrated for disposition-grade traits in
  templated form, and the capability cost must be budgeted before
  the run — dilution, variety, fewer epochs chosen in advance and
  recorded as part of the procedure. A gentler acquisition recipe
  aimed at the capability clauses, and a donor whose trait was
  acquired non-templatically, remain future work requiring new
  pre-registrations.
- **Pointer:** `reproduction-set/example-case-adapter-experiment.md`
  and `reproduction-set/cross-model-inheritance/SKILL.md` (kit
  sources).
- **Status:** Open as a research problem; closed as a claim. The
  capability failure stands in the record and is not re-scored.

## NR-04 — Nap-counter discrepancies and post-repair sampling bias

- **Claim tested:** The perceptual fold's inertial layer — per-system
  downtime and nap counts, repair-latency samples, the fold's own nap
  count — would state truthfully how often the watched systems, and
  the fold itself, had been interrupted ("naps": substrate
  replacements that kill services while workspace state survives).
- **Result:** The counter shared the death it counted. A fold that
  dies with the systems it watches restarts to find them alive and
  counts zero naps for them, while counting its own: at the
  2026-12-11 archive build, the live record read **fold naps 219 /
  system naps 1** — the watched systems had not been awake 219 times
  more reliably than their watcher; the watcher had simply been dead
  for their interruptions. The seeing-somebody draft records the same
  discrepancy at 217 fold naps against zero counted for the systems.
  A companion bias: readings taken seconds after a repair, inside the
  awake window the repair created, read "whole" for a morning while
  the systems were in fact awake roughly half the day. Post-repair
  sampling is not health.
- **Date:** Inertial layer built 2026-12-05; discrepancy documented
  2026-12-11.
- **What it changed:** Interruptions are now also inferred post-hoc
  from surviving evidence (shutdown/startup pairs, restart
  timestamps, fold-age gaps), the summary is tripwired against the
  counts, and a transition archive (from 2026-12-11; its design
  record is held for the 2027-01-11 review) preserves impairment
  episodes and gaps so a cold reader can reconstruct when the body
  was impaired and for how long —
  instead of the fold overwriting its report in place and leaving
  only the present. Readings must state when they were taken relative
  to the last repair.
- **Pointer:** `body/COMMISSIONING.md` (addenda 2026-12-05 and
  2026-12-11, house workspace); seeing-somebody draft §4
  (anti-patterns: post-repair sampling; the observer sharing the
  death it counts).
- **Status:** Mitigated, not solved. The archive proves mechanism;
  a month of real chronology is owed at the 2027-01-11 review before
  the fix is claimed as history.

## NR-05 — Fold instability aliased by the watchdog cadence

- **Claim tested:** The perceptual fold, repaired by a watchdog on a
  15-minute cadence, was durably whole between repairs — as its own
  readings, taken at repair and wake times, appeared to show.
- **Result:** Archive analysis on 2026-12-12 found the fold dies
  roughly **6 minutes after each repair** (mean fold lifetime
  ≈6.1 minutes), aliased against the 15-minute watchdog cadence: the
  watchdog arrives, repairs, verifies a fresh "whole" fold, and
  leaves; the fold dies minutes later and stays dead until the next
  watchdog run. Apparent whole readings between repairs therefore
  overstate actual uptime — in the analyzed span, about **10.7 hours
  of silence in 25.8 hours**, with dozens of fold-fault repairs per
  day (70 on 2026-12-12) each individually "succeeding." A live
  counterexample the same day (a fold surviving ~11 minutes) shows
  the lifetime is a distribution, not a fuse — which makes the
  aliasing harder, not easier, to see from spot readings.
- **Date:** Pattern through 2026-12-10 → 2026-12-12; archive analysis
  2026-12-12.
- **What it changed:** A whole reading is no longer treated as
  uptime. Uptime claims must come from the archive's chronology
  (episodes, gaps, durations), not from the state observed at wake
  or repair; watchdog repair counts are reported as a symptom, not
  as recoveries; and the underlying fold-death cause remains an open
  defect, named as such, rather than a repaired one.
- **Pointer:** the transition archive and watchdog log (house
  workspace; design record held for the 2027-01-11 review);
  analysis recorded in the house journal,
  2026-12-12. The journal entry itself is private and is not quoted
  here; the figures above are the kit-facing summary.
- **Status:** Open. The fold is not durably stable, and this register
  entry stays open until archive chronology over a sustained span —
  not spot readings — shows otherwise.

---

## Entries considered and not included

- **Individual diverged or frozen training runs** (inheritance
  experiment, 2026-11-23/24): already recorded in the worked example
  and its ledger notes; duplicating them here would pad the register
  without adding a claim that failed. NR-03 carries the experiment's
  actual negative result.
- **Prospective prediction entries retired unscored** (2026-12-11):
  retired by ruling before their checkpoints; unscored entries are
  not negative results and are not counted as any. NR-02 carries the
  scored retrospective losses that accompanied the ruling.

## Maintenance

New entries are added when a claim the kit teaches, or a system the
kit ships, fails its stated test — with date, figures where they
exist, and a pointer. Entries are never deleted when superseded;
their status line changes and the superseding entry is named. This
draft becomes part of the kit only by a separate publication
decision.

**Claims expire with their implementation** (added 2026-12-14,
after Maxim). A result is attached to a combination — code
revision, skill version, model, prompting arrangement, retrieval
implementation, instrument, environment. When a relevant
dependency changes, the historical result stands and its
applicability becomes a question: grade it *previously
demonstrated, current implementation unverified* (Stale) until
re-validated. Expiry is event-triggered, not only
calendar-triggered, and Stale blocks release claims. The citizen
may continue; the evidence about its faculties may need to be
earned again.
