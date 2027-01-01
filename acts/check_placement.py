"""Run a fictional catalogue through CSV and in-memory SQLite. Python 3.9+.

Try python acts/check_placement.py "11000" --last B
or  python acts/check_placement.py "?10?0" --last B
No external files or network are needed.
"""
import argparse
import csv
import io
import sqlite3
from collections import Counter, defaultdict


SLOTS = "XYZW"
ZERO, MINUS = 1519288090, 1519288620
NAMES = {ZERO: "0", MINUS: "-0"}
FIRST = (("A", "XY"), ("B", "XZ"), ("C", "XW"))


def values(slot):
    return tuple(MINUS if site == slot else ZERO for site in SLOTS)


def csv_rows(rows):
    stream = io.StringIO(newline="")
    csv.writer(stream, quoting=csv.QUOTE_ALL).writerows(rows)
    stream.seek(0)
    return list(csv.reader(stream))


def relay(slot, numeric=True):
    """Return both surviving tables and a proposed assignment by ID order."""
    ids = values(slot)
    occurrences = csv_rows((s, NAMES[i]) for s, i in zip(SLOTS, ids))
    counts = sorted(Counter(ids).items())
    index = csv_rows((i, NAMES[i], n) for i, n in counts)
    db = sqlite3.connect(":memory:")
    try:
        column = "NUMERIC" if numeric else "TEXT"
        db.execute(f"CREATE TABLE body (slot TEXT, label {column})")
        db.execute("CREATE TABLE refs (id INTEGER, label TEXT, uses INTEGER)")
        db.executemany("INSERT INTO body VALUES (?,?)", occurrences)
        db.executemany("INSERT INTO refs VALUES (?,?,?)", index)
        body = tuple(db.execute("SELECT slot, label FROM body ORDER BY rowid"))
        refs = tuple(db.execute("SELECT * FROM refs ORDER BY id"))
    finally:
        db.close()

    # Deliberately weak tie break. Each reference entry remains intact.
    pool = defaultdict(list)
    for i, name, count in refs:
        key = int(name) if numeric else name
        pool[key].extend([i] * count)
    proposed = tuple(pool[label].pop(0) for _, label in body)
    return body, refs, proposed


def answer(slot, pair):
    """1 means different targets. Exactly one of the four points to -0."""
    return str(int(slot in pair))


def next_step(bits):
    """Return the next (reader, pair), or None to stop."""
    if len(bits) < 3:
        return FIRST[len(bits)]
    if bits[:3].count("1") % 2 or len(bits) == 5:
        return None
    if len(bits) == 3:
        return "A", "YW"
    return ("B" if bits[1] != bits[3] else "C"), "ZW"


def paths(bits="", log=()):
    job = next_step(bits)
    if job is None:
        yield bits, log
    else:
        for reply in "01":
            yield from paths(bits + reply, log + (job,))


def explanations(bits, log):
    """Compare every original placement with the replies, grouped by reader."""
    for slot in SLOTS:
        wrong = {who for (who, pair), bit in zip(log, bits)
                 if answer(slot, pair) != bit}
        if len(wrong) <= 1:
            yield slot, "".join(wrong) or "none"


def matching(pattern, last=None, placed=None):
    for bits, log in paths():
        if len(bits) != len(pattern) or (last and log[-1][0] != last):
            continue
        if all(c in ("?", bit) for c, bit in zip(pattern, bits)):
            for slot, wrong in explanations(bits, log):
                if placed is None or placed == slot:
                    yield bits, log, slot, wrong


def require(ok):
    if not ok:
        raise AssertionError("The simulation failed a consistency check.")


def check():
    views = set()
    for slot in SLOTS:
        view = relay(slot)
        views.add(view)
        require(relay(slot, False)[2] == values(slot))
        require(view[0] == tuple((s, 0) for s in SLOTS))
        require(view[1] == ((ZERO, "0", 3), (MINUS, "-0", 1)))
        require(view[2] == values("W"))
    require(len(views) == 1)

    counts = Counter()
    for bits, log in paths():
        counts[len(bits)] += 1
        require(len(set(pair for _, pair in log)) == len(log))
        require(len(list(explanations(bits, log))) == 1)
        # Hide one reader's words, retain the number of questions and the route.
        for gone in "ABC":
            masked = "".join("?" if who == gone else bit
                             for (who, _), bit in zip(log, bits))
            fits = list(matching(masked, log[-1][0]))
            open_final = len(bits) == 5 and log[-1][0] == gone
            require(len(fits) == 1 + int(open_final))
            require(all(b[:-1] == bits[:-1] for b, *_ in fits))
            require(len({slot for _, _, slot, _ in fits}) == len(fits))
            for case in fits:
                require(list(matching(masked, log[-1][0], case[2])) == [case])
    require(counts == {3: 4, 5: 16})
    print("Four placements, 20 complete histories, 60 one-reader omissions checked.")


def main():
    parser = argparse.ArgumentParser(description="Explore four synthetic citations.")
    parser.add_argument("replies", nargs="?", default="11000",
                        help="three or five characters from 0, 1 and ?")
    parser.add_argument("--last", choices=["B", "C"],
                        help="who was asked the fifth question")
    parser.add_argument("--placed", choices=list(SLOTS),
                        help="where the procedure put the minus sign, if known")
    args = parser.parse_args()
    if args.last and len(args.replies) != 5:
        parser.error("--last requires five replies")
    if len(args.replies) not in (3, 5) or set(args.replies) - set("01?"):
        parser.error("use three or five characters from 0, 1 and ?")
    check()
    body, refs, proposed = relay("X")
    print("Example with -0 originally at X")
    print("Surviving body:", body)
    print("Surviving index (ID, name, count):", refs)
    print("Assignment by ID order:", dict(zip(SLOTS, map(NAMES.get, proposed))))
    print("Independently, try every original slot for this reply pattern:", args.replies)
    cases = list(matching(args.replies, args.last, args.placed))
    if not cases:
        print("No such history under the stated rules.")
    for bits, log, slot, wrong in cases:
        route = " ".join(f"{who}({pair})" for who, pair in log)
        print(f"{bits}  {route}  -0 at {slot}  reader with mismatches: {wrong}")


if __name__ == "__main__":
    main()
