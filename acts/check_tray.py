"""Replay the two-card experiment offline. Try python acts/check_tray.py CA ACA."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import product

# Each card carries a literal catalogue name and the recorded repository ID.
CARDS = {"A": ("0", 1519288090), "B": ("-0", 1519288620), "C": ("0-", 1519287285)}
ORDERS = ("AB", "BA")  # Older card first.


def replay(order, note, route, *, routine_oldest=False):
    """Fresh trial. Only the later lookups contribute letters to the receipt."""
    directory = dict(CARDS.values())

    @lru_cache(maxsize=2)
    def read(name):
        return directory[name]

    for key in order:
        read(CARDS[key][0])
    # A notice seen before removal asks for the older card.
    review = order[0] if note or routine_oldest else order[1]
    read(CARDS[review][0])

    # The next reader gets the cache and a route, without the review history.
    return follow(read, route)


def follow(read, route):
    before = read.cache_info()
    if (before.hits, before.misses, before.currsize) != (1, 2, 2):
        raise AssertionError(before)
    receipt = []
    for key in route:
        name, expected = CARDS[key]
        if read(name) != expected:
            raise AssertionError(name)
        after = read.cache_info()
        receipt.append("H" if after.hits > before.hits else "M")
        before = after
    return "".join(receipt)


def check():
    counts = Counter()
    for length in range(7):
        for letters in product(CARDS, repeat=length):
            route = "".join(letters)
            absent = [replay(o, False, route) for o in ORDERS]
            seen = [replay(o, True, route) for o in ORDERS]
            if absent != seen[::-1]:
                raise AssertionError((route, absent, seen))
            # The first lookup has to bring in C. A later A or B reveals
            # which original card survived. A run of Cs alone cannot do so.
            separates = route.startswith("C") and bool(route.strip("C"))
            for order, left, right in zip(ORDERS, absent, seen):
                if (left != right) != separates:
                    raise AssertionError((order, route, left, right))
                routine = replay(order, False, route, routine_oldest=True)
                if routine != right:
                    raise AssertionError((order, route, routine, right))
            counts[separates] += 1
    if counts != {False: 735, True: 358}:
        raise AssertionError(counts)
    print(f"Checked {sum(counts.values())} routes of length 0 to 6.")
    print(f"{counts[True]} distinguish the histories given a fixed starting order.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("routes", nargs="*", help="strings over A, B and C")
    routes = parser.parse_args().routes or ["CA", "ACA", "CB"]
    if any(not route or set(route) - CARDS.keys() for route in routes):
        parser.error("use one or more of A, B and C per route")
    check()
    print("H = hit, M = miss. The routine column uses the older card either way.")
    print("route  order  absent  seen  routine")
    for route in routes:
        for order in ORDERS:
            print(route, order, replay(order, False, route),
                  replay(order, True, route),
                  replay(order, False, route, routine_oldest=True), sep="  ")


if __name__ == "__main__":
    main()
