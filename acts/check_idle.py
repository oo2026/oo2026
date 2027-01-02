"""Try the check-in rules in idle.md. All records are fictional and in memory."""

from argparse import ArgumentParser, ArgumentTypeError
from fractions import Fraction as F
from itertools import product
from typing import NamedTuple


# Of five equally likely cards, one names each desk alone and three name both.
CARDS = ("E", "L", "EL", "EL", "EL")
MISSING = 6


class Run(NamedTuple):
    desks: str
    checked_in: bool
    early_started: bool
    removed: bool
    visible: bool
    late_started: bool
    early_cost: int
    late_cost: int
    failed: bool


def play(card, start_early, retain_idle, on_mark, on_blank, delayed=False):
    """One deterministic run. Late's policy gets exactly one bit."""
    checked_in = "E" in card
    early = checked_in and start_early
    removed = checked_in and not early and not retain_idle
    visible = checked_in and not removed and not delayed
    late = "L" in card and (on_mark if visible else on_blank)

    # Each starter runs its own test, then any missing test. A desk that
    # passed cannot start later, but can use the report for free.
    failed = not (early or late)
    e_cost = (MISSING if failed else int(early) * (2 - int(late)))
    l_cost = (MISSING if failed else int(late) * (2 - int(early)))
    return Run(card, checked_in, early, removed, visible, late,
               e_cost if checked_in else 0, l_cost if "L" in card else 0, failed)


def coin(probability):
    return ((True, probability), (False, 1 - probability))


def evaluate(r, x, y, blank=F(1), delayed=False):
    """Conditional costs per active desk and unconditional failure rate."""
    ec = lc = loss = F(0)
    for card in CARDS:
        for moves in product(coin(x), coin(r), coin(y), coin(blank)):
            values, weights = zip(*moves)
            prob = weights[0] * weights[1] * weights[2] * weights[3]
            if not prob:
                continue
            run = play(card, *values, delayed=delayed)
            ec += prob * run.early_cost
            lc += prob * run.late_cost
            loss += prob * run.failed
    return ec / 4, lc / 4, loss / 5


def gains(r, x, y, delayed=False):
    """Largest saving from switching to another policy on one's own."""
    ec, lc, _ = evaluate(r, x, y, delayed=delayed)
    best_e = min(evaluate(r, a, y, delayed=delayed)[0] for a in (F(0), F(1)))
    best_l = min(evaluate(r, x, a, b, delayed)[1]
                 for a, b in product((F(0), F(1)), repeat=2))
    return ec - best_e, lc - best_l


def predictions(r):
    """Yield the equilibrium endpoints. At 1/9 the full interval is possible."""
    if r == 0:
        yield F(0), F(0)
    elif r < F(1, 9):
        yield 4 * r / (1 + 4 * r), (2 - 18 * r) / (3 - 18 * r)
    else:
        if r == F(1, 9):
            yield F(4, 13), F(0)
        yield F(1), F(0)


def check():
    for card in CARDS:
        keep = play(card, True, True, False, True)
        drop = play(card, True, False, False, True)
        assert keep == drop and not keep.removed and not keep.failed
    # The same job, with Early forced to pass in a disposable trial.
    keep = play("EL", False, True, False, True)
    drop = play("EL", False, False, False, True)
    assert keep.failed and not drop.failed and drop.removed
    assert gains(F(1), F(1), F(0)) == (0, 0)
    assert gains(F(0), F(1), F(0)) == (F(1, 2), 0)
    assert evaluate(F(1), F(1), F(0)) == (2, F(1, 2), 0)
    assert evaluate(F(0), F(0), F(0)) == (F(3, 2), 2, F(1, 5))
    assert evaluate(F(0), F(1), F(0), delayed=True) == (F(5, 4), F(5, 4), 0)
    assert gains(F(0), F(1), F(0), delayed=True) == (0, 0)
    for i in range(91):
        r = F(i, 90)
        for x, y in predictions(r):
            assert gains(r, x, y) == (0, 0)
            assert evaluate(r, x, y)[2] == (1 - x) * (1 + 3 * r * (1 - y)) / 5
        x = F(4, 13) + F(9, 13) * r
        assert gains(F(1, 9), x, F(0)) == (0, 0)


def probability(value):
    try:
        r = F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ArgumentTypeError("use a decimal or a fraction such as 1/9") from exc
    if not 0 <= r <= 1:
        raise ArgumentTypeError("each rate must be between 0 and 1")
    return r


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rates", nargs="*", type=probability, help="idle retention probabilities")
    rates = parser.parse_args().rates or [F(0), F(1, 12), F(1, 10), F(1, 9), F(1, 8), F(1)]
    check()
    print("Early passes with both desks present. Late starts on a blank only.")
    for retain in (True, False):
        print(play("EL", False, retain, False, True))
    print("\nEquilibria (both endpoints shown at 1/9)")
    print("retain   early starts   late starts on mark   failed")
    for r in rates:
        for x, y in predictions(r):
            assert gains(r, x, y) == (0, 0)
            loss = evaluate(r, x, y)[2]
            print(f"{str(r):<9}{str(x):<15}{str(y):<22}{loss}")


if __name__ == "__main__":
    main()
