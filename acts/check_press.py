"""Two print jobs and one withdrawn tip. Run offline with Python 3.9+."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def infer(n, early, main, spare, any_job):
    """Partition jobs into observable cases under the one-slot rules."""
    cells = (n - any_job, early - spare, any_job - main,
             main + spare - any_job, any_job - early)
    if min(cells) < 0:
        raise ValueError("These totals cannot come from the stated rules.")
    neither, first_main, spare_only, both, late_only = cells
    return both + late_only, late_only, spare_only


def job(read, changed, flagged, early, late, trial):
    """The old name is 0. A returned 1 represents -0. None means no answer."""
    # Independent lookup on a miss, or a catch on a trial before the live job.
    caught = read and changed and flagged
    first_main = not read or (trial and caught)
    misprint = read and changed and not (trial and caught)
    spare = early and not first_main
    from_press = misprint and flagged and late
    answer = int(changed) if (first_main and early) or from_press else None
    return answer, spare, misprint, from_press


def batch(trial, late_miss, spare_miss=0):
    counts = Counter()
    replies = []
    # The same trip carries either early answer unless spare_miss is changed.
    for a, b, coin, trip in product(range(5), range(5), range(2), range(5)):
        read, changed, flag = a != 0, b == 0, bool(coin)
        first_main = not read or (trial and changed and flag)
        early = trip != (0 if first_main else spare_miss)
        late = trip != late_miss
        answer, spare, error, repair = job(read, changed, flag, early, late, trial)
        # Replay without the tip. The early slot now carries the main answer.
        old = job(False, changed, flag, trip != 0, late, trial)[0]
        main = answer is not None
        replies.append(answer)
        counts.update(n=1, early=int(early), main=int(main), spare=int(spare),
                      any_job=int(main or spare), changed=int(answer == 1),
                      errors=int(error), repairs=int(repair),
                      gained=int(main and old is None), lost=int(not main and old is not None))
    totals = tuple(counts[k] for k in ("n", "early", "main", "spare", "any_job"))
    actual = tuple(counts[k] for k in ("repairs", "gained", "lost"))
    return totals, actual, replies, counts


def check_totals():
    # All possible rows, including lookup, missed deliveries and both scan times.
    rows = set()
    for case in product((False, True), repeat=6):
        ans, spare, _, repair = job(*case)
        early = case[3]
        old = job(False, *case[1:])[0]
        main = ans is not None
        rows.add((early, main, spare, main or spare, repair,
                  main and old is None, not main and old is not None))
    checked = 0
    for n in range(1, 9):
        for sample in combinations_with_replacement(sorted(rows), n):
            e, m, s, t, repairs, gained, lost = map(sum, zip(*sample))
            assert infer(n, e, m, s, t) == (repairs, gained, lost)
            checked += 1
    return checked


def choice(p, fee):
    """Maximize expected credits. p is the chance that -0 is required."""
    def wrong(q, name):
        return q if name == 0 else 1 - q

    # Net expected value of a late verified answer is 4 - 3 = 1.
    # A spare sent early earns 1.6 and leaves room for that late answer.
    def finish(q):
        if q in (0, 1):
            return F(4), "verified"
        options = [(F(4 - 7), "look up")]
        for name in (0, 1):
            risk = wrong(q, name)
            audit = risk / 2 - F(8, 100)
            gain = F(8, 5) - 20 * risk + max(0, audit)
            action = "print and inspect" if audit > 0 else "print"
            options.append((gain, (action, name)))
        return max(options, key=lambda x: x[0])

    options = [finish(p)]
    for name in (0, 1):
        catch = wrong(p, name) / 2
        # An alarm rules out the trial name. Silence changes the odds too.
        q = (p - catch * (name == 0)) / (1 - catch)
        fallback, action = finish(q)
        options.append((4 * catch + (1 - catch) * fallback - fee,
                        ("trial", name, "if quiet", action)))
    return max(options, key=lambda x: x[0])


def run():
    assert choice(F(1, 2), 2) == choice(F(1, 2), 3) == (-3, "look up")
    assert choice(F(1, 5), 2) == (F(-54, 25), ("trial", 0, "if quiet", ("print", 0)))
    assert choice(F(1, 5), 3) == (F(-119, 50), ("print and inspect", 0))
    print("Early  Main  Spare  Any  |  Repairs  Gained  Lost  |  Misprints")
    for trial, miss in ((True, 0), (False, 0), (False, 1)):
        totals, actual, replies, audit = batch(trial, miss)
        assert infer(*totals) == actual
        assert audit["changed"] == 24 and totals[2] == 56
        assert audit["errors"] == (20 if trial else 40)
        if trial:
            baseline = replies
        elif miss == 0:
            assert replies == baseline
        print(*totals[1:], "|", *actual, "|", audit["errors"])
    # Break the physical assumption while preserving every observed total.
    base, real, letters, _ = batch(False, 1)
    other, hidden, altered, _ = batch(False, 0, spare_miss=1)
    assert base == other and Counter(letters) == Counter(altered)
    assert real[1] == 4 and hidden[1] == 0
    print("Same totals with a different early route. Actual gains:", real[1], hidden[1])
    print("Batches checked through size eight:", check_totals())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("counts", nargs="*", type=int, metavar="COUNT",
                        help="optional totals in order N Early Main Spare Any")
    args = parser.parse_args()
    if not args.counts:
        run()
    elif len(args.counts) != 5:
        parser.error("Supply N Early Main Spare Any, or no arguments.")
    else:
        try:
            print("Repairs, gained, lost:", *infer(*args.counts))
        except ValueError as problem:
            parser.error(str(problem))
