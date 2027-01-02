# Which field did the reader lose?

A reader has a damaged slip from [six name checks](replies.md). Two desks, K and L, each checked three names, `0-`, `0` and `-0`. The slip still gives **either the desk or the name**. The other field is gone.

The clerk knows which check the slip belongs to. Can the clerk help the reader recover the missing field without learning which one was lost?

In this fictional exercise the clerk sends **A** or **B**. The reader stops if the job is clear. Otherwise the reader asks “One more?” and the clerk sends **0** or **1**. The reader must always recover the right job. Compare two runs of the same job with the same hints, changing only which field survived. **Can we keep the decision to ask the same, without ever asking a question the reader can already answer?**

## Try it with a slip

The clerk secretly chooses one of the six cells and writes its desk and name on separate slips. Jobs may repeat. The reader looks at just one, out of the clerk's sight. Both know the table. For every job the clerk privately tosses a fresh coin. In a cell with two choices, use the first on heads and the second on tails. The clerk reads out the letter and saves the digit until asked.

| Desk | `0-` | `0` | `-0` |
| :---: | :---: | :---: | :---: |
| K | A0 | A1 or B1 | B0 |
| L | A1 | A0 or B0 | B1 |

Suppose the job is K's check of `-0`. The clerk sends **B**.

| What survived | Jobs still possible | What the digit **0** settles |
| :--- | :--- | :--- |
| Desk K | K checked `0` or `-0` | The name was `-0` |
| Name `-0` | K or L checked `-0` | The desk was K |

The reader asks in either case. Try the middle column as well. **Every letter leaves exactly two candidates in the surviving row or column.** The digit separates them. Even a clerk who knows the cell and the coin toss sees precisely the same exchange whichever field survived.

Suppose all six jobs are equally likely, the loss is independent of the job and the coin is fair. With a name, the two desks are equally likely after the letter. With a desk, the two possible names have odds of two to one because only the middle column uses both letters. If a mistake costs four units and asking costs one, asking beats even the best guess in every case.

## Why keep a choice in the middle?

Could we fix the letter in every cell? No letter can occur in three cells of a row. A reader who knows only the desk could never separate all three with a single digit.

Suppose A occurs just once in a row. On hearing A a reader who kept that desk can stop. A reader who kept the name must also be able to stop, so the other cell in that column can offer only B.

Now a reader who kept that name and hears B can stop too. B must therefore occur just once in the other row. This forces the remaining two columns to have B in the first row and A in the other. In either column, the letter settles the desk but the desk and letter together leave two possible names. The decision to ask gives the loss away.

The same reasoning applies with A and B exchanged. Each letter must occur twice per row, so one cell in each row must offer both. Every row now requires a question, so each column must offer the same letters at both desks. This leaves exactly six arrangements of the letters, one for each ordering of the three columns above. The [offline search](check_slip.py) checks all 729 possibilities.

## A choice that outlives its note

Change one rule. The clerk tosses the coin once each morning, and today `0` uses **A**. In the morning a reader kept the name `0`, heard **A** and then **1**, and recovered desk K. That afternoon the same reader gets a new slip drawn independently from all six jobs. The clerk's note about the day's choice has disappeared. The reader remembers the earlier exchange and knows the rule.

Replay K's check of `-0`. The first hint is still **B**.

- If the desk survived, B rules out `0-` and the earlier exchange rules out `0`. The reader stops.
- If the name survived, either desk could have checked `-0`. The reader asks.

Now the decision to ask tells the clerk exactly which field survived. With two independent, uniformly drawn jobs, this happens in **one pair out of nine**. The morning job has to be in the middle column (one chance in three). The afternoon job has to be in the outer column with the opposite letter (another one in three). A fresh choice for each job brings the chance down to zero. The earlier letter can stay in everyone's records.

There is a reason to toss the coin even for a cell with one entry. If the clerk flips it only for `0` and the reader can hear it, the sound gives away the name. A reader holding the desk can stop. A reader holding the name still has to ask.

From the profile repository root, run `python acts/check_slip.py` with Python 3.9 or later. It replays the slips, tries all ordered job pairs and checks every allowed letter against both possible surviving fields. The example concerns only this exchange. Timing, other queries and [later edits](placement.md) can tell a different story.

[Six checks and two damaged slips](replies.md) · [What remains of an act?](overview.md) · [All notes](README.md)
