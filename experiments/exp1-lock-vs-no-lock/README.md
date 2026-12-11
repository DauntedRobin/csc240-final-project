# Experiment 1: Lock vs. No Lock

**Question it answers:** Does `threading.Lock` stop overselling when 1,000 buyers hit at once, and does Python's GIL already stop it without a lock?
**Requirements it covers:** never oversell during a rush; all-or-nothing (whole quantity or reject); quantity 1–4, anything else invalid; outcome and seats left for each request; requests at the same time; the A–G in-order sample; 100 runs (see `docs/coverage.md`).
**Activity log:** `docs/activity-logs/Python_Activity_Log_1_Lock_vs_No_Lock 2.docx`

## How to run
Python 3 (tested on 3.15, standard build with the GIL). No packages to install. Start in this folder:
```
cd experiments/exp1-lock-vs-no-lock
python3 exp1.py
```
Takes about a minute (300 rushes of 1,000 threads).

## Results
Part A: in-order requests, capacity 10.

| Case | Input | Expected | Actual | Match? |
|---|---|---|---|---|
| A | qty 4 | Confirmed, 6 remain | Confirmed, 6 remain | ✅ |
| B | qty 4 | Confirmed, 2 remain | Confirmed, 2 remain | ✅ |
| C (near miss) | qty 3, 2 remain | Rejected: not enough seats, 2 remain | Rejected: not enough seats, 2 remain | ✅ |
| D (boundary) | qty 2, 2 remain | Confirmed, 0 remain | Confirmed, 0 remain | ✅ |
| E | qty 1, 0 remain | Rejected: sold out | Rejected: sold out | ✅ |
| F (invalid) | qty 0 | Rejected: invalid quantity | Rejected: invalid quantity | ✅ |
| G (invalid) | qty 5 | Rejected: invalid quantity | Rejected: invalid quantity | ✅ |

Part B: capacity 100, 1,000 requests of 1 seat, 100 runs per version.

| Case | Input | Expected | Actual | Match? |
|---|---|---|---|---|
| No lock, 1 ms payment gap | 1,000 threads × 100 runs | Oversells in most runs | Oversold in 100/100 runs; 101 to 550 confirmed; worst run −450 remaining | ✅ |
| No lock, no gap | 1,000 threads × 100 runs | Still oversells sometimes, just less | 100/100 runs correct, the bug never showed up | ❌ |
| Lock, 1 ms payment gap | 1,000 threads × 100 runs | Exactly 100 / 900 / 0 every run | 100/100 runs correct | ✅ |

The table above is from my Dec 8 run (Activity Log 1). My slides and proposal use my later run on Dec 10, with the same pattern: no lock with the 1 ms gap was 0/100 correct, 112 to 467 confirmed, worst run −367 remaining; no lock, no gap 100/100; lock 100/100.
A re-run by Claude on Dec 10 also gave the same pattern: 0/100, 100/100, 100/100 (no-lock-gap range 113 to 465 confirmed). Exact numbers change from run to run.

## Unresolved errors and what remains untested
- No errors or crashes. The no-lock version gives wrong counts with no warning.
- "No lock, no gap" passing does **not** mean the code is safe; the bug is in the code but was not triggered. Guess (not tested): check + subtract finishes well inside Python's 0.005 s thread switch interval.
- `sold + remaining = capacity` held even in the worst oversold run (550 + −450 = 100), so that check alone does not catch overselling; `remaining >= 0` is needed too.
- Not tested here: the 2-seat and mixed rushes, timing (both in Experiment 2), invalid quantities during a rush, the free-threaded (no-GIL) build.
