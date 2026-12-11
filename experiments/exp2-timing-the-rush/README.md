# Experiment 2: Simulating and Timing the Rush

**Question it answers:** With threads and a lock, are the totals right in every run of all three sample rushes, and how long does a rush take?
**Requirements it covers:** how long a rush takes; end-of-rush checks (sold + remaining = capacity, remaining never negative, each confirmed request got exactly its quantity); requests at the same time, winners can change but totals can't; outcome of every request; all three sample rushes; 100 runs (see `docs/coverage.md`).
**Activity log:** `docs/activity-logs/Python_Activity_Log_2_Simulating_and_Timing_the_Rush 2.docx`

This uses the same `buy()` rules as Experiment 1, always with the lock. The code is copied into `exp2.py`, so it runs on its own.

## How to run
Python 3 (tested on 3.15, standard build with the GIL). No packages to install. Start in this folder:
```
cd experiments/exp2-timing-the-rush
python3 exp2.py
```
Takes under a minute. It also writes `rush3_outcomes.txt` here: every request's outcome from the last Rush 3 run.

## Results
100 runs per rush. The clock (`time.perf_counter()`) starts at the start signal, after all threads are created, and stops when the last thread finishes.

| Case | Input | Expected | Actual | Match? |
|---|---|---|---|---|
| Rush 1 | capacity 100, 1,000 × 1 seat | 100 confirmed, 900 rejected, 0 remaining every run | 100/100 runs passed every check | ✅ |
| Rush 2 | capacity 50, 200 × 2 seats | 25 confirmed, 175 rejected, 0 remaining every run | 100/100 runs passed every check | ✅ |
| Rush 3 | capacity 100, 1,000 × random 1–4 seats | sold + remaining = 100, remaining ≥ 0, each confirmed got its quantity | 100/100 runs passed; 34 to 47 confirmed, always 100 sold | ✅ |
| Winners change | all three rushes | different winners from run to run | 100 different winner groups in 100 runs, each rush | ✅ |
| Timing | all three rushes | under a second per rush; Rush 2 fastest | average: Rush 1 97.4 ms, Rush 2 10.4 ms, Rush 3 100.2 ms | ✅ |

Times from the Dec 8 log (fastest / average / slowest ms): Rush 1 61.8 / 97.4 / 174.4; Rush 2 7.4 / 10.4 / 13.3; Rush 3 61.9 / 100.2 / 203.5.
My slides and proposal use my later run on Dec 10: all three rushes 100/100. Times (fastest / average / slowest ms): Rush 1 29.9 / 91.1 / 165.0; Rush 2 2.7 / 3.6 / 6.7; Rush 3 32.3 / 105.5 / 306.5. Rush 3 confirmed 34 to 50. Winner groups: 100, 92 and 100.
A re-run by Claude on Dec 10: all three rushes 100/100 again; averages 100.0, 4.4 and 106.8 ms; Rush 2 had 96 different winner groups. Times and winners change every run.

## Unresolved errors and what remains untested
- No errors or crashes; no run failed a check.
- Times vary a lot for the same work (Rush 1: 61.8 to 174.4 ms), so one run is not enough to report a time. Times are from one computer only.
- In the last mixed rush, threads created last tended to win (middle winner C0833). Guess (not tested): early threads were still starting up.
- Not tested: invalid quantities during a rush, these rushes without the lock, how long creating the threads takes, other computers, the free-threaded (no-GIL) build, a thread pool instead of one thread per request.
