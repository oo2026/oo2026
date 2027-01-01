# The check changed zero rows. Did it matter?

A catalogue editor finds this receipt after a review.

| Reader | ID sent to the directory | Name returned | Rows changed |
| :--- | ---: | :--- | ---: |
| B | 1519288620 | `-0` | 0 |

The entry is correct. A sent an early correction and later voted on the entry. **Would the team have finished without A?**

Four ways of running the check produce exactly this receipt. Only one would have let the team finish on its own.

## A note that has disappeared

The two names and IDs come from the [original observations](evidence/recovery/by-id.json). The reading list, participants and events below are fictional. The [experiment](check_recheck.py) runs in memory.

One citation should point to `-0`. B has saved `0` and its real ID, 1519288090. C has saved `-0` and its real ID, 1519288620. Each pair matches a [recorded repository](continue.md). The readers disagree about which one the citation meant.

1. A posts the correct name and ID. B and C copy them. The note disappears.
2. B checks an ID against the directory and updates the local entry only if it differs from the result.
3. B and C each vote for the ID in their copy. A votes for `-0`. Two matching votes settle the citation. Otherwise the team pauses.

A can help twice. Without the note, A can still vote with C. Without the vote, the copies that B and C took from the note still agree. To find out whether the team depended on A, remove **both** contributions in the same trial.

## Two questions about the check

**What started it?** A clock can start the check on a fixed schedule. Alternatively, receiving the note can put the check in a queue. A queued check can run long after the note disappears.

**Where did the ID come from?** B can read it from the row being checked, or from a slip saved independently with this particular citation. In the experiment the slip is accurate and available even if A never participates.

| Trigger | ID source | Both contributions | Note only | Vote only | Neither |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Clock | Slip | `-0` | `-0` | `-0` | **`-0`** |
| Clock | Row | `-0` | `-0` | `-0` | Pause |
| Note | Slip | `-0` | `-0` | `-0` | Pause |
| Note | Row | `-0` | `-0` | `-0` | Pause |

Read the last column from the top. With the clock and slip, B would look up 1519288620 and fix the old entry. With the clock and row, B would look up 1519288090 and receive a perfectly accurate answer about `0`. In the last two cases, no one would have queued the check.

The receipt at the top belongs to **all four** cases in the first result column. Even an exact copy of the directory request and response leaves both questions open. Skipping the check would leave the actual vote unchanged. In the first case it would also remove the team’s only way to finish without A.

## Can we answer in one pass?

Suppose at most one of B and C starts with the wrong reference. Either reader may run any number of the checks above. We have to decide what to retain when the note is copied. We do not yet know which checks will run before the vote. The following rule lets us discard the old entries.

- When the note is copied, mark the reader whose entry changed, if any.
- When a check runs on a fixed schedule using an independent slip, clear that reader’s mark, **even if the check changes zero rows**.
- At the deadline, a remaining mark means the team would have paused without A.

The mark tracks a difference between two histories. In the history without A, a lookup by the row’s own ID preserves either valid entry. A check triggered by the missing note never runs. Only the scheduled check with the slip can fix the discrepancy. This proves the rule for any sequence of these checks.

Could we save just whether *some* entry changed? Suppose the only later check uses the clock and slip for B. It would fix an error at B and leave an error at C untouched. A single yes or no loses that distinction. With no other record of the old entries, three states suffice and are necessary for all possible schedules. They are *neither*, *B* and *C*. A schedule with no checks distinguishes *neither* from the other two.

Once the vote is over, a single bit can record the answer. Keeping a history of the marks would also reveal whose earlier copy differed.

## Can a second run replace the mark?

Suppose we know the four possible rules but cannot tell which one B used. If we can restart from the same old copies, try one more run. Withhold the note and **keep A’s vote**. The team can always finish. Count how many entries the checks fix before the vote.

In the example, the clock and slip fix one entry. The other combinations fix none. The vote ends at `-0` every time. The work done before it tells us whether A’s vote was needed.

More generally, compare two counts. How many entries did the note fix on the first run? How many did the checks fix in the run with only A’s vote? Each count is zero or one. If the first exceeds the second, the team would pause without A. Otherwise it would finish. The first count is the number of initial errors. The second counts how many would be repaired without the note. Removing A’s vote cannot affect those earlier checks under these rules.

We can keep these two counts without attaching names to them. The test does require a faithful restart. Copying the already corrected entries into the second run would hide the very difference we wanted to measure.

## Try it offline

From the profile repository root, run this with Python 3.9 or later and SQLite support.

```sh
python acts/check_recheck.py
```

The program prints the table and tests both predictions against separate runs without A. It tries either target, every allowed pair of starting copies, and every sequence of up to three checks on B or C. Across the four combinations of A’s contributions, that gives 14,040 runs.

Both methods assume the same initial conditions and the same rules across trials. The one-pass method also requires us to know which rules apply. A clock that A alone arranged, a slip copied from A, or a reader who changes plans when A announces a vote would require a fresh analysis. The result concerns the decision at the deadline. It says nothing about how much time A saved along the way.

[Did the withdrawal change the action?](withdrawal.md) · [Who was asked next?](placement.md) · [All notes](README.md)
