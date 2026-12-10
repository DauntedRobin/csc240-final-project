# Python Activity Log 1: Lock vs. No Lock
# Question: Does threading.Lock stop overselling when 1,000 buyers hit at once,
# and does Python's GIL already stop it without a lock?
# Run: python3 exp1.py

import threading
import time

RUNS = 100


class Show:
    def __init__(self, capacity, use_lock=True, payment_delay=0.0):
        self.capacity = capacity
        self.remaining = capacity
        self.use_lock = use_lock
        self.payment_delay = payment_delay  # pretend payment time, in seconds
        self.seat_lock = threading.Lock()
        self.results_lock = threading.Lock()
        self.results = []  # (customer, quantity, outcome, seats_given)

    def _check_and_sell(self, quantity):
        if quantity < 1 or quantity > 4:
            return "Rejected: invalid quantity", 0
        if self.remaining == 0:
            return "Rejected: sold out", 0
        if quantity > self.remaining:
            return "Rejected: not enough seats", 0
        if self.payment_delay:
            time.sleep(self.payment_delay)  # gap between the check and the sell
        self.remaining -= quantity
        return "Confirmed", quantity

    def buy(self, customer, quantity):
        if self.use_lock:
            with self.seat_lock:  # check and sell happen as one step
                outcome, given = self._check_and_sell(quantity)
        else:
            outcome, given = self._check_and_sell(quantity)
        with self.results_lock:
            self.results.append((customer, quantity, outcome, given))
        return outcome


def part_a_in_order():
    print("PART A: in-order requests, capacity 10")
    show = Show(10)
    requests = [
        ("A", 4, "Confirmed", 6),
        ("B", 4, "Confirmed", 2),
        ("C", 3, "Rejected: not enough seats", 2),
        ("D", 2, "Confirmed", 0),
        ("E", 1, "Rejected: sold out", 0),
        ("F", 0, "Rejected: invalid quantity", 0),
        ("G", 5, "Rejected: invalid quantity", 0),
    ]
    all_ok = True
    for customer, qty, expected_outcome, expected_left in requests:
        outcome = show.buy(customer, qty)
        ok = outcome == expected_outcome and show.remaining == expected_left
        all_ok = all_ok and ok
        status = "PASS" if ok else "FAIL"
        print(f"  {customer}  qty {qty}  {outcome:<27} {show.remaining} remain  {status}")
    print("  Part A:", "PASS" if all_ok else "FAIL")
    print()


def rush(capacity, quantities, use_lock, payment_delay):
    show = Show(capacity, use_lock, payment_delay)
    go = threading.Event()

    def buyer(customer, qty):
        go.wait()  # every buyer waits for the same start signal
        show.buy(customer, qty)

    threads = [threading.Thread(target=buyer, args=(f"C{i:04}", q))
               for i, q in enumerate(quantities)]
    for t in threads:
        t.start()
    go.set()  # start the rush
    for t in threads:
        t.join()

    confirmed = sum(1 for r in show.results if r[2] == "Confirmed")
    rejected = len(show.results) - confirmed
    sold = sum(r[3] for r in show.results)
    return confirmed, rejected, show.remaining, sold


def part_b_rushes():
    print(f"PART B: capacity 100, 1,000 requests of 1 seat, {RUNS} runs each")
    print("  expected every run: 100 confirmed, 900 rejected, 0 remaining")
    tests = [
        ("No lock, 1 ms payment gap", False, 0.001),
        ("No lock, no gap", False, 0.0),
        ("Lock, 1 ms payment gap", True, 0.001),
    ]
    for name, use_lock, delay in tests:
        bad_runs = 0
        worst = None
        confirmed_counts = []
        for _ in range(RUNS):
            confirmed, rejected, remaining, sold = rush(100, [1] * 1000, use_lock, delay)
            confirmed_counts.append(confirmed)
            ok = (confirmed == 100 and rejected == 900 and remaining == 0
                  and sold + remaining == 100)
            if not ok:
                bad_runs += 1
                if worst is None or confirmed > worst[0]:
                    worst = (confirmed, rejected, remaining, sold)
        print(f"  {name}: {RUNS - bad_runs}/{RUNS} runs correct, "
              f"confirmed ranged {min(confirmed_counts)} to {max(confirmed_counts)}")
        if worst:
            c, r, left, sold = worst
            print(f"    worst run: {c} confirmed, {r} rejected, {left} remaining, "
                  f"sold + remaining = {sold + left}")


if __name__ == "__main__":
    part_a_in_order()
    part_b_rushes()
