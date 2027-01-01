"""Check the envelope experiment with exact fractions. Python 3.9 or later.

    python acts/check_envelope.py
    python acts/check_envelope.py 4/5 6/7 9/10

The note proves that after a pass a known good copy is kept and a reset
leads to a rebuild with probability at least 2/3. Solve the remaining
choices, then check each participant's responses against the four histories.
"""
from argparse import ArgumentParser, ArgumentTypeError
from fractions import Fraction as F
from itertools import product

WORK, LOSS = 49, 128
KEEP, REBUILD = 0, 1
HISTORIES = tuple(product((False, True), repeat=2))  # old fault, reset


def rate(text):
    try:
        result = F(text)
    except (ValueError, ZeroDivisionError):
        result = None
    if result is None or not 0 <= result <= 1:
        raise ArgumentTypeError("use a probability from 0 to 1, e.g. 4/5")
    return result


def check(condition):
    if not condition:
        raise AssertionError("inconsistent calculation")


def quotes(action, p):
    """Yield (probability, amount visible or None, amount if accepted)."""
    ordinary = 64 * action
    yield F(3, 4), ordinary, ordinary
    for amount in (16, 48):
        yield p / 8, amount, amount
        yield (1 - p) / 8, None, amount


def replacement(action):
    return sum(prob * actual for prob, _, actual in quotes(action, F(1)))


def gains(p, sealed, failed=False):
    """Net gains on a good delivery. After a test failure only REBUILD applies."""
    discard = {0: 0, 64: 1, 16: 0, 48: int(not failed), None: sealed}
    totals = []
    for action in (KEEP, REBUILD):
        net = F(-WORK * action)
        for prob, shown, actual in quotes(action, p):
            b = discard[shown]
            net += prob * ((1 - b) * actual + b * replacement(action))
        totals.append(net)
    return tuple(totals)


def reset_advantage(p, b):
    keep, rebuild = gains(p, b)
    return rebuild - keep / 2


def solutions(p):
    """Return the extreme equilibria. When distinct, every point between works."""
    low, high = reset_advantage(p, 0), reset_advantage(p, 1)
    if low > 0:
        return [(F(1), F(0))]
    if low == 0:
        return [(F(2, 3), F(0)), (F(1), F(0))]
    check(high > 0)
    # The advantage is affine in the discard probability.
    return [(F(2, 3), -low / (high - low))]


def best_response(prob, advantage):
    if prob > 0:
        check(advantage >= 0)
    if prob < 1:
        check(advantage <= 0)


def verify(p, s, b):
    keep, rebuild = gains(p, b)
    fix_failure = gains(p, 0, failed=True)[REBUILD]
    best_response(1, fix_failure)
    best_response(0, rebuild - keep)
    best_response(s, rebuild - keep / 2)

    # Accumulate histories using only what the helper sees.
    errors = expense = profit = F(0)
    weights = [F(0), F(0)]  # good deliveries after a pass, by action
    for fault, reset in HISTORIES:
        passed = reset or not fault
        repair = s if reset else F(int(fault))
        for action, mass in [(KEEP, 1 - repair), (REBUILD, repair)]:
            bad = fault and action == KEEP
            errors += mass * bad / 4
            expense += mass * (WORK * action + LOSS * bad) / 4
            if not bad:
                if passed:
                    weights[action] += mass
                profit += mass * ((keep, rebuild)[action] if passed
                                  else fix_failure) / 4

    # An envelope has the same likelihood under either action.
    next_cost = sum(weights[i] * replacement(i) for i in (0, 1)) / sum(weights)
    if p:
        best_response(0, 16 - next_cost)
        best_response(1, 48 - next_cost)
    if p < 1:
        best_response(b, 32 - next_cost)
    check(0 < replacement(KEEP) < 32 < 48 < replacement(REBUILD) < 64)
    # Acting alone, the owner rebuilds only after failure.
    check(profit > 0 and expense + profit < F(WORK + LOSS, 4))
    return errors, expense, profit


def main():
    parser = ArgumentParser(description="Try different early-opening rates.")
    parser.add_argument("rates", type=rate, nargs="*", metavar="P")
    args = parser.parse_args()
    # Locate the zero of the advantage when every sealed quote is accepted.
    a, b = (reset_advantage(p, 0) for p in (F(0), F(1)))
    boundary = -a / (b - a)
    check(boundary == F(6, 7))
    print("Early-opening boundary:", boundary)
    print("p   rebuild after reset   discard sealed   errors   joint cost   owner cost   helper gain")
    for p in args.rates or [F(0), F(4, 5), boundary, F(9, 10), F(1)]:
        cases = solutions(p)
        for s, discard in cases:
            errors, cost, gain = verify(p, s, discard)
            decision = str(discard) if p < 1 else "-"
            print(f"{str(p):<3} {str(s):<21} {decision:<16} {str(errors):<8} "
                  f"{str(cost):<12} {str(cost + gain):<12} {gain}")
        if len(cases) > 1:
            print("      All intervening rebuild rates also work at this boundary.")


if __name__ == "__main__":
    main()
