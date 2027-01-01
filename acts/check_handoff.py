"""Test interrupted handoffs in a four-row fictional catalogue, entirely in memory.

Run python acts/check_handoff.py --help from the profile repository root.
"""
import argparse
import sqlite3
from collections import deque
from contextlib import closing
from functools import lru_cache
from itertools import combinations, permutations, product

OLD, APPROVED, GOAL = "0000", "1110", "1111"
DEFAULT = ("1423", "2413", "3412")
ORDERS = tuple(map("".join, permutations("1234")))


def make_trial(db):
    db.execute("CREATE TABLE refs (slot INTEGER PRIMARY KEY, name TEXT NOT NULL)")

    @lru_cache(maxsize=None)
    def trial(state, order, visits, atomic):
        # Recreate a snapshot. Only the four stored names survive a handoff.
        db.executemany("INSERT OR REPLACE INTO refs VALUES (?, ?)",
                       ((i, "-0" if b == "1" else "0") for i, b in enumerate(state, 1)))

        def read():
            rows = db.execute("SELECT name FROM refs ORDER BY slot")
            return "".join("1" if name == "-0" else "0" for name, in rows)

        if atomic:
            db.execute("BEGIN")
        if read() != APPROVED:
            for slot in order[:visits]:
                db.execute("UPDATE refs SET name = '-0' WHERE slot = ? AND name = '0'",
                           (int(slot),))
        if atomic:
            if visits < 4:
                db.rollback()
            else:
                db.commit()
        return read()

    return trial


def find_failure(trial, orders, start=OLD, atomic=False, expected=None):
    """Return a shortest sequence of stops and a wrong finish, or None."""
    goal = expected or (APPROVED if start == APPROVED else GOAL)
    seen = {start}
    queue = deque([(start, ())])
    while queue:
        state, path = queue.popleft()
        # Prefer a witness which can finish with the last program still present.
        last = path[-1][0] if path else orders[0]
        for order in dict.fromkeys((last, *orders)):
            finish = trial(state, order, 4, atomic)
            if finish != goal:
                return path + ((order, 4, finish),)
            for visits in range(1, 4):
                after = trial(state, order, visits, atomic)
                if after not in seen:
                    seen.add(after)
                    queue.append((after, path + ((order, visits, after),)))
    return None


def survey(trial):
    for bits in product("01", repeat=4):
        state = "".join(bits)
        want = APPROVED if state == APPROVED else GOAL
        for order in ORDERS:
            for atomic in (False, True):
                if trial(state, order, 4, atomic) != want:
                    raise AssertionError((state, order, atomic))
    print("All 24 orders agree on all 16 inputs when they finish in one run.")

    failures = set()
    for size in (1, 2, 3):
        tested = failed = minimal = 0
        for group in combinations(ORDERS, size):
            tested += 1
            for start in (OLD, APPROVED):
                if find_failure(trial, group, start, atomic=True):
                    raise AssertionError(("atomic", group, start))
            if find_failure(trial, group, APPROVED):
                raise AssertionError(("approved", group))

            bad = find_failure(trial, group) is not None
            early = set().union(*(o[:o.index("4")] for o in group))
            if bad != (early == set("123")):
                raise AssertionError(("order test", group))
            if bad:
                failed += 1
                failures.add(group)
                if all(sub not in failures for sub in combinations(group, size - 1)):
                    minimal += 1
        print(f"Size {size} | {tested} groups | {failed} fail | {minimal} minimal")
    print("One transaction per run passed the same survey.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="*", help="row orders such as 1423 2413 3412")
    parser.add_argument("--start", default=OLD,
                        help="four bits, e.g. 1000 for a partially updated copy")
    parser.add_argument("--expect", choices=(APPROVED, GOAL),
                        help="independent expectation for the test, hidden from the updater")
    parser.add_argument("--atomic", action="store_true",
                        help="roll back a stopped run on the chosen orders")
    parser.add_argument("--survey", action="store_true",
                        help="also test all groups of up to three orders in both modes")
    args = parser.parse_args()
    orders = tuple(dict.fromkeys(args.orders)) or DEFAULT
    if any(order not in ORDERS for order in orders):
        parser.error("each order must contain each of 1, 2, 3 and 4 exactly once")
    if len(args.start) != 4 or set(args.start) - set("01"):
        parser.error("--start needs four binary digits")

    with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
        trial = make_trial(db)
        goal = args.expect or (APPROVED if args.start == APPROVED else GOAL)
        failure = find_failure(trial, orders, args.start, args.atomic, goal)
        print(f"Start {args.start} | expected {goal} | orders {' '.join(orders)}")
        if failure is None:
            print("Every reachable snapshot gives the intended result on completion.")
        else:
            for order, visits, after in failure:
                event = "finish" if visits == 4 else f"stop after {visits}"
                print(f"  {order}  {event:12} -> {after}")
            print("The completed run differs from the expected edition.")
        if args.survey:
            survey(trial)


if __name__ == "__main__":
    main()
