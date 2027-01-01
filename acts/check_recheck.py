"""Can a check that writes nothing change whose help was needed?

Run python acts/check_recheck.py with Python 3.9+ and SQLite.
All working data are fictional and live in memory. No network is used.
"""
import sqlite3
from collections import Counter
from contextlib import closing
from itertools import product

ZERO, MINUS = 1519288090, 1519288620
NAMES = {ZERO: "0", MINUS: "-0"}
CHECKS = tuple(product("BC", ("clock", "note"), ("slip", "row")))
ROLES = ((True, True), (True, False), (False, True), (False, False))


def prepare(db):
    db.execute("CREATE TABLE directory (id INTEGER PRIMARY KEY, name TEXT)")
    db.executemany("INSERT INTO directory VALUES (?, ?)", NAMES.items())
    db.execute("CREATE TABLE copies (reader TEXT PRIMARY KEY, id INTEGER, name TEXT)")


def run(db, target, old, checks, note, vote):
    """Reset the trial, copy any early note, run checks and count final votes."""
    for reader, key in zip("BC", old):
        db.execute("INSERT OR REPLACE INTO copies VALUES (?, ?, ?)",
                   (reader, key, NAMES[key]))
    pending = set()
    early_changes = 0
    if note:
        for reader in "BC":
            changed = db.execute(
                "UPDATE copies SET id=?, name=? WHERE reader=? AND id<>?",
                (target, NAMES[target], reader, target))
            early_changes += changed.rowcount
            if changed.rowcount:
                pending.add(reader)

    receipts = []
    for reader, trigger, source in checks:
        # A note can queue a check even though the page is now blank.
        if trigger == "note" and not note:
            continue
        if source == "slip":
            key = target
        else:
            key, = db.execute("SELECT id FROM copies WHERE reader=?",
                              (reader,)).fetchone()
        rid, name = db.execute("SELECT id, name FROM directory WHERE id=?",
                               (key,)).fetchone()
        cursor = db.execute(
            "UPDATE copies SET id=?, name=? WHERE reader=? AND (id<>? OR name<>?)",
            (rid, name, reader, rid, name))
        receipts.append((reader, key, name, cursor.rowcount))
        # This check would also fix the old copy without A.
        if trigger == "clock" and source == "slip":
            pending.discard(reader)

    votes = [r[0] for r in db.execute("SELECT id FROM copies ORDER BY reader")]
    if vote:
        votes.append(target)
    winner, count = Counter(votes).most_common(1)[0]
    outcome = NAMES[winner] if count >= 2 else "pause"
    predicted_pause = bool(pending) if note else None
    return outcome, tuple(receipts), predicted_pause, early_changes


def require(ok):
    if not ok:
        raise AssertionError("Unexpected result in a simulated run.")


def demonstrate(db):
    print("Trigger  ID      Both   Note   Vote   Neither  Changes with vote only")
    receipts = set()
    for trigger, source in product(("clock", "note"), ("slip", "row")):
        check = (("B", trigger, source),)
        results = [run(db, MINUS, (ZERO, MINUS), check, *role) for role in ROLES]
        receipts.add(results[0][1])
        outcomes = "  ".join(f"{result[0]:5}" for result in results)
        later = sum(row[-1] for row in results[2][1])
        print(f"{trigger:7}  {source:6}  {outcomes}    {later}")
    require(receipts == {(("B", MINUS, "-0", 0),)})
    print("Same receipt with both roles (reader, ID, name, rows changed):",
          next(iter(receipts))[0])


def verify(db):
    trials = 0
    for target in NAMES:
        for old in product(NAMES, repeat=2):
            if target not in old:
                continue
            for size in range(4):
                for plan in product(CHECKS, repeat=size):
                    outcomes = []
                    for note, vote in ROLES:
                        result, log, flag, count = run(db, target, old, plan, note, vote)
                        if note and vote:
                            predicted_pause = flag
                            early = count
                        if vote and not note:
                            later = sum(record[-1] for record in log)
                        if note:
                            expected = tuple((r, target, NAMES[target], 0)
                                             for r, _, _ in plan)
                            require(log == expected)
                        outcomes.append(result)
                        trials += 1
                    require(outcomes[:3] == [NAMES[target]] * 3)
                    expected_last = "pause" if predicted_pause else NAMES[target]
                    require(outcomes[3] == expected_last)
                    require(0 <= later <= early <= 1)
                    require((early > later) == (outcomes[3] == "pause"))
    require(trials == 14040)
    print(f"Verified {trials:,} trials, including repeated checks and empty plans.")


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as connection:
        prepare(connection)
        demonstrate(connection)
        verify(connection)
