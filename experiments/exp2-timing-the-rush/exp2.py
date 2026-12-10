# Python Activity Log 2: Simulating and Timing the Rush
# Question: With threads and a lock, are the totals right in every run of all
# three sample rushes, and how long does a rush take?
# Run: python3 exp2.py

import random
import threading
import time

RUNS = 100


class Show:
    def __init__(self, capacity):
        self.capacity = capacity
        self.remaining = capacity
        self.seat_lock = threading.Lock()
        self.results_lock = threading.Lock()
        self.results = []  # (customer, quantity, outcome, seats_given)

    def buy(self, customer, quantity):
        if quantity < 1 or quantity > 4:
            outcome, given = "Rejected: invalid quantity", 0
        else:
            with self.seat_lock:  # check and sell happen as one step
                if self.remaining == 0:
                    outcome, given = "Rejected: sold out", 0
                elif quantity > self.remaining:
                    outcome, given = "Rejected: not enough seats", 0
                else:
                    self.remaining -= quantity
                    outcome, given = "Confirmed", quantity
        with self.results_lock:
            self.results.append((customer, quantity, outcome, given))


def run_rush(capacity, quantities):
    show = Show(capacity)
    go = threading.Event()

    def buyer(customer, qty):
        go.wait()  # every buyer waits for the same start signal
        show.buy(customer, qty)

    threads = [threading.Thread(target=buyer, args=(f"C{i:04}", q))
               for i, q in enumerate(quantities)]
    for t in threads:
        t.start()
    start = time.perf_counter()  # clock starts when the rush starts
    go.set()
    for t in threads:
        t.join()
    elapsed = time.perf_counter() - start
    return show, elapsed


def check(show, n_requests):
    confirmed = [r for r in show.results if r[2] == "Confirmed"]
    sold = sum(r[3] for r in confirmed)
    problems = []
    if len(show.results) != n_requests:
        problems.append("a request has no outcome")
    if show.remaining < 0:
        problems.append("remaining is negative")
    if sold + show.remaining != show.capacity:
        problems.append("sold + remaining != capacity")
    if any(r[3] != r[1] for r in confirmed):
        problems.append("a confirmed request got the wrong number of seats")
    if any(r[3] != 0 for r in show.results if r[2] != "Confirmed"):
        problems.append("a rejected request got seats")
    return len(confirmed), sold, problems


RUSHES = [
    ("Rush 1: capacity 100, 1,000 requests of 1 seat", 100,
     lambda: [1] * 1000, (100, 900, 0)),
    ("Rush 2: capacity 50, 200 requests of 2 seats", 50,
     lambda: [2] * 200, (25, 175, 0)),
    ("Rush 3: capacity 100, 1,000 requests of 1-4 seats (random)", 100,
     lambda: [random.randint(1, 4) for _ in range(1000)], None),
]

if __name__ == "__main__":
    for name, capacity, make_quantities, expected in RUSHES:
        times, winner_groups, confirmed_counts = [], set(), []
        good_runs = 0
        for _ in range(RUNS):
            quantities = make_quantities()
            show, elapsed = run_rush(capacity, quantities)
            n_confirmed, sold, problems = check(show, len(quantities))
            n_rejected = len(quantities) - n_confirmed
            if expected and (n_confirmed, n_rejected, show.remaining) != expected:
                problems.append(f"expected {expected}")
            if not problems:
                good_runs += 1
            else:
                print("  PROBLEM:", problems)
            times.append(elapsed * 1000)
            confirmed_counts.append(n_confirmed)
            winner_groups.add(frozenset(r[0] for r in show.results if r[2] == "Confirmed"))

        print(name)
        if expected:
            print(f"  expected every run: {expected[0]} confirmed, {expected[1]} rejected, "
                  f"{expected[2]} remaining")
        else:
            print("  expected every run: sold + remaining = capacity, remaining >= 0, "
                  "each confirmed request got its quantity")
        print(f"  runs passing every check: {good_runs}/{RUNS}")
        print(f"  last run: {n_confirmed} confirmed, {n_rejected} rejected, "
              f"{sold} sold, {show.remaining} remaining")
        if not expected:
            print(f"  confirmed ranged {min(confirmed_counts)} to {max(confirmed_counts)}")
        print(f"  different groups of winners across runs: {len(winner_groups)}")
        print(f"  rush time (ms): fastest {min(times):.1f}, "
              f"average {sum(times) / len(times):.1f}, slowest {max(times):.1f}")
        print()

    # save every request's outcome from the last mixed rush
    with open("rush3_outcomes.txt", "w") as f:
        for customer, qty, outcome, given in show.results:
            f.write(f"{customer}  qty {qty}  {outcome}  seats given {given}\n")
    print("Saved every request's outcome from the last Rush 3 run to rush3_outcomes.txt")
