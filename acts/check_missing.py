"""Can every pairing preserve the distinction between '0' and '-0'?

One argument per row. 1 = pass, 0 = fail, . = untested, ? = missing.
All data are local. With --check, enumerate small cases independently.
"""
import argparse
from itertools import product

YES = "yes"
NO = "no"
OPEN = "undetermined"
CONFLICT = "incompatible"


def assess(rows, allowance=0):
    """Fixed switches on rows and columns, with up to allowance extra local failures."""
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Supply a nonempty rectangle.")
    if set("".join(rows)) - set("01.?") or allowance not in (0, 1):
        raise ValueError("Use only 0, 1, . and ? with an allowance of 0 or 1.")
    good_rows, good_cols, failures = set(), set(), []
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            if cell == "1":
                good_rows.add(i)
                good_cols.add(j)
            elif cell == "0":
                failures.append((i, j))
    forced = [(i, j) for i, j in failures if i in good_rows and j in good_cols]
    if len(forced) > allowance:
        return CONFLICT
    if failures:
        return NO
    if allowance:
        return YES if all(set(row) == {"1"} for row in rows) else OPEN
    return YES if len(good_rows) == len(rows) and len(good_cols) == len(rows[0]) else OPEN


def plan(m, n, missing):
    """One minimum roster under the shared rule. None means no roster suffices."""
    if min(m, n) < 1 or missing < 0:
        raise ValueError("Require positive dimensions and a nonnegative loss budget.")
    width = min(m, n)
    if missing >= width:
        return None
    return {(i, j) for i in range(m) for j in range(n) if (j - i) % width <= missing}


def check_small_cases():
    """Compare the rule with all possible completed tables on small grids."""
    checked = 0
    for m, n in product(range(1, 4), repeat=2):
        area = m * n
        full = (1 << area) - 1
        for allowance in (0, 1):
            completions = set()
            for flags in product((0, 1), repeat=m+n):
                mask = sum((flags[i] & flags[m+j]) << (i*n+j)
                           for i in range(m) for j in range(n))
                completions.add(mask)
                if allowance:
                    for position in range(area):
                        completions.add(mask & ~(1 << position))
            verdict = {frozenset(): CONFLICT, frozenset([True]): YES,
                       frozenset([False]): NO, frozenset([True, False]): OPEN}
            for cells in product("01.", repeat=area):
                seen = sum((v != ".") << i for i, v in enumerate(cells))
                passed = sum((v == "1") << i for i, v in enumerate(cells))
                possible = frozenset(x == full for x in completions if (x & seen) == passed)
                rows = ["".join(cells[i:i+n]) for i in range(0, area, n)]
                for marker in (".", "?"):
                    sample = [row.replace(".", marker) for row in rows]
                    if assess(sample, allowance) != verdict[possible]:
                        raise AssertionError((sample, allowance))
                checked += 1

            # The all-pass table is possible. To distinguish it from a failing
            # table after r erasures, more than r selected entries must differ.
            differences = [full ^ x for x in completions if x != full]
            for missing in range(min(m, n) + 1):
                valid = {s for s in range(1 << area)
                         if all(bin(s & diff).count("1") > missing for diff in differences)}
                if allowance:
                    expected = {full} if missing == 0 else set()
                    if valid != expected:
                        raise AssertionError((m, n, missing, valid))
                else:
                    selected = plan(m, n, missing)
                    if selected is None:
                        if valid:
                            raise AssertionError((m, n, missing))
                    else:
                        choice = sum(1 << (i*n+j) for i, j in selected)
                        if choice not in valid or len(selected) != min(bin(s).count("1") for s in valid):
                            raise AssertionError((m, n, missing, selected))
    print("Partial tables across both models:", checked)
    print("Minimum rosters checked for every grid from 1 by 1 through 3 by 3.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rows", nargs="*", help="Quote rows containing question marks.")
    parser.add_argument("--check", action="store_true", help="Run the exhaustive checks.")
    args = parser.parse_args()
    if args.check:
        check_small_cases()
    if args.rows or not args.check:
        rows = args.rows or ["11.", ".11", "1.?"]
        try:
            shared = assess(rows)
            exception = assess(rows, 1)
        except ValueError as exc:
            parser.error(str(exc))
        print("Do all pairs pass?")
        print("Shared switches:", shared)
        print("One local failure allowed:", exception)


if __name__ == "__main__":
    main()
