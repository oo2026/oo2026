# The test passes. Should we rebuild the old catalogue?

A catalogue once imported the names [`0` and `-0`](continue.md). The old test report is unavailable. It might never have been written, or it might have been withdrawn. Today, a fresh import keeps the two names distinct. Before trusting the old catalogue, ask one question.

**Did anyone reset the converter before today's test?**

Consider two records of actions in a fictional experiment. A note about the test changes which work is worth doing. A receipt for the work changes whether two participants can both gain from doing it.

## A note about the test

Suppose the missing report gives us no clue about the old import. Give it an even chance of having lost the minus sign. A tester independently flips a fair coin to decide whether to keep the settings or reset the converter to preserve the sign. Unchanged settings repeat the old behavior exactly. A reset leaves the old catalogue untouched.

The catalogue itself can only be checked at delivery, too late to fix it. Before then, we can either keep it or build a fresh copy from a trusted source. A rebuild costs 2 units and always works. Delivering a faulty catalogue costs 5 units.

| Old copy | Settings for today's test | Result | Best choice given settings and result |
| :--- | :--- | :--- | :--- |
| Good | Kept | Pass | Keep |
| Faulty | Kept | Fail | Rebuild |
| Good | Reset | Pass | Rebuild |
| Faulty | Reset | Pass | Rebuild |

Each row has probability 1/4. Cover the first column when making the choice.

With only the test result, one of the three passes hides a faulty copy. Keeping the old copy after a pass costs 5/3 on average, less than a rebuild. We rebuild only after a failure. The average cost across all four rows is **1.75**.

With the settings note, a pass after a reset leaves the old copy at even odds. Keeping it now risks an average cost of 2.5. We rebuild in both reset rows and after the failure. The average cost falls to **1.50**.

The best guess about the old copy is right **three times in four** with or without the note. After a reset, either guess wins half the time. The decision changes because rebuilding pays off once the chance of a fault exceeds 2/5, below the 1/2 needed to favor a guess of “faulty.”

## A record of the work

Now suppose the owner and a helper both see the test result. Only the helper sees the settings note. The owner could act alone at an average cost of 1.75. Can they share the 0.25 saved by the extra information?

They agree before seeing either signal to share credit for a single delivery. Each cares about expected net gain in the same units. The helper chooses whether to rebuild and bears the cost of doing so. The owner bears the loss on a faulty delivery. They can independently check the delivered copy and, for now, whether a rebuild took place. The original report can stay missing.

| Evidence at delivery | Owner gives helper | Helper keeps after work |
| :--- | ---: | ---: |
| Good copy, kept | 0.20 | 0.20 |
| Faulty copy, kept | 0 | 0 |
| Good copy, rebuilt | 2.12 | 0.12 |

Why give more **net** credit for preserving a good copy? A bonus for every rebuild could reward a helper for creating work. Here a helper who knows the copy is good loses 0.08 by spoiling it and then rebuilding it, even if spoiling it costs nothing.

If the helper estimates a fault probability $q$, keeping earns $0.20(1-q)$ on average. Rebuilding earns 0.12. The helper prefers to rebuild exactly when $q > 0.4$, the same threshold as before.

Across the four rows, the helper keeps one copy and rebuilds three. The owner now spends **1.64** on average, a quarter of 0.20 plus three quarters of 2.12. The helper gains **0.14** after costs. The owner's saving of 0.11 and the helper's gain of 0.14 account for the whole 0.25. If the owner could already get a trustworthy settings note for free, acting alone would cost 1.50 and this arrangement would lose its appeal.

## How often must the record survive?

Suppose every rebuild has the same chance $p$ of leaving a verifiable receipt, whatever the history. Without it, a successful rebuild looks just like a good copy kept. Nobody can fabricate a receipt or influence its survival. The final quality check always works.

Allow transfers to depend only on final quality and whether the receipt survives. Limit each transfer to the range from 0 to 5, the loss on a faulty delivery. Require the same decision threshold for **every** possible risk estimate $q$, so the rule will still work if the mix of cases changes. Measure both participants’ gains on the original four equally likely rows.

**A 40% chance of a surviving receipt suffices.** For $p \ge 0.4$, give 0.20 for a good delivery without a receipt, zero for a faulty one and $0.20 + 1.92/p$ for a good delivery with a receipt. The extra credit of $1.92/p$ arrives with probability $p$, so a rebuild still earns 2.12 on average before costs. At the boundary, the receipt earns exactly 5.

**Can a lower rate work?** Call these transfers $x$, $y$ and $z$, respectively. At a fault risk of 0.4, keeping earns $0.6x+0.4y$ and rebuilding earns $x+p(z-x)-2$. For the helper’s preference to switch there, these must be equal. Rearranging gives

$$
2 = p(z-x) + 0.4(x-y) \le p(5-x) + 0.4x.
$$

If $p < 0.4$, the right side falls short of 2 unless $x=5$. Equality then forces $y=0$ and, whenever a receipt can appear, $z=5$. The owner spends 5 either way, in credit for a good delivery or in loss for a faulty one.

**Change just one requirement.** If the rule only has to work at risks of 0, 1/2 and 1, a receipt rate of **39.5%** works with transfers of 0.30, 0 and 5. At a risk of 45%, however, keeping earns 0.165 and rebuilding earns 0.1565. The helper keeps a copy worth rebuilding.

The old report can be absent in every row. What matters here is whether someone recorded the conditions of a later test, and whether someone else can recognize the work that followed.

Run [the offline check](check_rebuild.py) with `python acts/check_rebuild.py` from the profile repository root. It enumerates the four histories and checks the boundary and the counterexample with exact fractions. The credits and rates belong only to this thought experiment.

[What a missing report can tell us](missing.md) · [Try the name experiment](continue.md) · [All notes](README.md)
