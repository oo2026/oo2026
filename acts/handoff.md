# Can we forget a retired program?

Three programs agree on every input when they run to completion. Any two can take turns on a fresh job, stop after any row and resume each other's work. **All three together can finish with the wrong answer.** The first program can be gone by the time the other two go to work.

## Two editions

A fictional catalogue has four rows. Each cites one of two real repositories, [`0` or `-0`](evidence/recovery/by-id.json). For the diagrams, write **0** for the literal name `0` and **1** for the literal name `-0`.

| Incoming copy | What the editor wants |
| --- | --- |
| `0000` · a draft with four placeholders | `1111` · replace all four |
| `1110` · a separate, approved edition | `1110` · preserve the last reference |

Only these two kinds of copy enter the process. On each start, a program reads the four names. If it sees `1110`, it leaves the copy alone. Otherwise it sets every row to `-0`. The programs differ only in the order in which they visit rows.

Each write survives a stop. Any available version can resume the job, as often as needed. It gets the current rows, with no record of the incoming edition or the last program's decision.

## A handoff that passes every pair test

| Program | Visit order | Rows it can change before row 4 |
| :---: | :---: | :---: |
| A | `1423` | 1 |
| B | `2413` | 2 |
| C | `3412` | 3 |

Start a draft. Let each program visit one row and stop.

```text
              A              B              C
    0000 ──────────▶ 1000 ──────────▶ 1100 ──────────▶ 1110
    draft           A retires                        approved?
```

The next run accepts `1110` and changes nothing. A genuine approved copy would look exactly the same. If the four names are all that survived, even a new program written from scratch cannot reliably choose between preserving the last reference and replacing it.

Compare two histories. If A never ran, B and C cannot change row 1 before changing row 4. Once row 4 of a draft becomes `-0`, it stays that way. So B and C can never take a fresh draft to `1110`. If A ran once and left `1000` behind, **the same two programs can now make that mistake**. The argument for the other pairs just changes the row number.

## What is worth carrying forward?

For a fresh draft, a successor can check a proposed combination without keeping the old programs. For each version, save the set of rows it visits before row 4. Take the union over versions that could work on the same copy.

- If any of rows 1, 2 and 3 is missing from that union, a draft cannot reach `1110`.
- If all three are present, run each version up to, but excluding, row 4. That reaches `1110` as soon as the last missing row changes.

This test asks what **could** happen. It cannot tell you which programs actually ran. Keep separate histories for copies that cannot pass between the same programs. Otherwise a test can reject a combination that no copy could ever encounter.

For fresh drafts, changing C to `4312` makes all three programs visit row 4 before row 3. Another option is to commit all four rows together and roll back an interrupted run. Neither remedy recovers the origin of a copy that already reads `1110`.

**When can a batch leave the old history behind?** If you can still identify every unfinished draft independently, update just row 4 of each one and verify the write. None of those copies can subsequently reach `1110` under these rules. A forgotten copy on another machine would still need its own check.

## Try to break the handoff

Run [the offline checker](check_handoff.py) from the profile repository root with Python 3.9 or later and SQLite.

```sh
python acts/check_handoff.py --survey
python acts/check_handoff.py 2413 3412
python acts/check_handoff.py 2413 3412 --start 1000
python acts/check_handoff.py 1423 2413 4312
python acts/check_handoff.py --atomic
```

The checker stores the names as text in an in-memory database. It simulates stops between row visits. It explores every reachable snapshot, trying each permitted next program until it finds a wrong finish or runs out of new states. Revisiting the same snapshot adds no choices under these rules.

There are 24 possible row orders. Of the 2,024 groups of three distinct orders, 1,512 can fail. In **eight** of those groups every pair passes. The checker calls a failing group minimal if removing any member makes it pass. The survey checks the union test against the database runs and repeats the trials with one transaction per run.

Try `--start 1110` with `--expect 1110`, then with `--expect 1111`. Only the checker gets the expectation. The program doing the work sees the same four names both times.

[Which lookup erases the difference?](tray.md) · [What remains of an act?](overview.md) · [All notes](README.md)
