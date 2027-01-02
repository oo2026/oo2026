"""Replay the fictional checks in slip.md and search the possible first hints."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


JOBS = tuple(product(("K", "L"), ("0-", "0", "-0")))
LETTERS = ("A", "AB", "B") * 2
DIGITS = (0, 1, 0, 1, 0, 1)


def candidates(kept, letter, table):
    """Use just one surviving field and the letter visible to the reader."""
    return [i for i, job in enumerate(JOBS) if kept in job and letter in table[i]]


def read(kept, letter, table, digit=None):
    options = candidates(kept, letter, table)
    if digit is not None:
        options = [i for i in options if DIGITS[i] == digit]
    return [JOBS[i] for i in options]


def possible_digits(table, letter):
    """Try every assignment of a second hint to jobs that allow this letter."""
    cells = [i for i, allowed in enumerate(table) if letter in allowed]
    conflicts = [(i, j) for i, j in combinations(cells, 2)
                 if JOBS[i][0] == JOBS[j][0] or JOBS[i][1] == JOBS[j][1]]
    for digits in product("01", repeat=len(cells)):
        code = dict(zip(cells, digits))
        if all(code[i] != code[j] for i, j in conflicts):
            return code
    return None


def exposed(table):
    """Jobs where some allowed letter makes the question reveal the surviving field."""
    result = set()
    for i, job in enumerate(JOBS):
        for letter in table[i]:
            keep_desk, keep_name = (len(candidates(v, letter, table)) for v in job)
            if (keep_desk == 1) != (keep_name == 1):
                result.add(job)
    return result


def search():
    fixed = Counter()
    solutions = set()
    for table in product(("A", "B", "AB"), repeat=len(JOBS)):
        if any(possible_digits(table, letter) is None for letter in "AB"):
            continue
        count = len(exposed(table))
        if "AB" not in table:
            fixed[count] += 1
        if count == 0:
            solutions.add(table)

    assert min(fixed) == 2
    assert solutions == {row * 2 for row in product(("A", "B", "AB"), repeat=3)
                         if len(set(row)) == 3}
    print("Exposed jobs | usable fixed tables")
    for count, tables in sorted(fixed.items()):
        print(f"{count:12} | {tables}")
    print(len(solutions), "tables always recover the job without exposing the field.")


def two_jobs():
    """Compare all ordered job pairs under independent and daily choices."""
    exposed_pairs = Counter()
    for rule, first, flip, later in product(("fresh", "daily"), range(6), "AB", range(6)):
        letter = flip if LETTERS[first] == "AB" else LETTERS[first]
        # After recovering the first job the reader knows the job and the letter.
        possible = LETTERS
        if rule == "daily" and LETTERS[first] == "AB":
            possible = tuple(letter if opts == "AB" else opts for opts in LETTERS)
        for second_flip in ("AB" if rule == "fresh" else flip):
            hint = second_flip if LETTERS[later] == "AB" else LETTERS[later]
            decisions = [len(candidates(v, hint, possible)) > 1 for v in JOBS[later]]
            if decisions[0] != decisions[1]:
                exposed_pairs[rule] += 1
    assert exposed_pairs["fresh"] == 0
    rate = Fraction(exposed_pairs["daily"], 6 * 2 * 6)
    assert rate == Fraction(1, 9)
    print("With one choice per day the decision reveals the field in", rate, "of job pairs.")


def replay():
    runs = 0
    for i, job in enumerate(JOBS):
        for letter in LETTERS[i]:
            for kept in job:
                assert len(read(kept, letter, LETTERS)) == 2
                assert read(kept, letter, LETTERS, DIGITS[i]) == [job]
                runs += 1
    print(runs, "recoveries with a fresh choice.")

    # Obtain the earlier job from a name and the two hints. The earlier
    # letter now identifies the day's choice for the middle column.
    earlier = "A"
    assert read("0", earlier, LETTERS, 1) == [("K", "0")]
    reused = tuple(earlier if opts == "AB" else opts for opts in LETTERS)
    later = ("K", "-0")
    print("Replaying", later, "with first hint B")
    for kept in later:
        for label, table in (("fresh", LETTERS), ("reused", reused)):
            before = read(kept, "B", table)
            ask = len(before) > 1
            answer = read(kept, "B", table, 0) if ask else before
            assert answer == [later]
            print(label, "kept", kept, "candidates", before, "ask" if ask else "stop")
    assert later not in exposed(LETTERS)
    assert later in exposed(reused)

    # A flip heard only on middle-column jobs reveals the name before the digit.
    audible = tuple(opts if name == "0" else "" for (_, name), opts in zip(JOBS, LETTERS))
    assert read("K", "A", audible) == [("K", "0")]
    assert read("0", "A", audible) == [("K", "0"), ("L", "0")]
    print("With an audible middle-only flip, desk K can stop and name 0 must ask.")


if __name__ == "__main__":
    replay()
    two_jobs()
    search()
