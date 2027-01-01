# Who was asked next?

A fictional catalogue cites [`0` and `-0`](continue.md) at four places, **X**, **Y**, **Z** and **W**. The index survives a move to a new database.

| Name | Repository ID | Times cited |
| :--- | ---: | ---: |
| `0` | 1519288090 | 3 |
| `-0` | 1519288620 | 1 |

Both IDs match the [original records](evidence/recovery/by-id.json). The counts are right. The body of the catalogue now reads `0 0 0 0`.

**Which place should get the minus sign?**

## How to lose a connection

The [offline experiment](check_placement.py) exports two CSV tables. One keeps the index above. The other keeps a place and a name on each row. The link from each place to its repository ID has been dropped.

Even with every CSV field quoted, importing the names in the second table into a SQLite column declared `NUMERIC` turns both strings into the integer zero in this experiment. Declaring that column `TEXT` preserves the sign.

Suppose a program fills the four places in order, using the entries in increasing ID order as many times as the index specifies. It puts `-0` at W. If the original was X, two citations are now wrong. Every name, ID and count in the index still checks out.

Try moving the original minus sign from X to W and running the same import again. The two surviving tables are identical. A program that passes the W example can still fail the X example. A useful check compares **each place with its target** before and after the move.

## Three readers can help

Suppose three readers can still consult the original. Each can answer one kind of question about two places. Did they cite different targets? Write `1` for yes and `0` for no. At most one reader can give wrong answers. That reader may answer either way on every question. We trust the counts in the index.

Ask A about XY, B about XZ and C about XW. Here are all the answers if everyone is right.

| Place of `-0` | A · XY | B · XZ | C · XW |
| :---: | :---: | :---: | :---: |
| X | 1 | 1 | 1 |
| Y | 1 | 0 | 0 |
| Z | 0 | 1 | 0 |
| W | 0 | 0 | 1 |

Any two correct replies identify the place. Every row has an odd number of ones. A single wrong reply changes that to even, so if the three answers match a row we can stop.

Suppose instead we hear `110`. X, Y and Z are all possible. The readers answered different questions, so we cannot settle this by majority vote.

## Let one answer choose the next reader

Ask **A** about **YW**. The pair YW contains the minus sign exactly when XZ does not. A’s new reply and B’s first reply should therefore be opposite.

| What happened | Who can we trust now? | Ask about |
| :--- | :--- | :--- |
| Opposite replies | B. At least one of A and B is reliable, so B’s first reply was right. The error in the opening three must be elsewhere. | ZW |
| Equal replies | C. One of A and B has made an error. | ZW |

The final reader can tell us the truth about ZW, hence about its complement XY, and has already answered one other question correctly. That gives us two reliable comparisons.

For example, let A answer `0` about YW. B had said `1` about XZ, so we ask B the last question. If B answers `0` about ZW, XY must be `1`. With XZ also `1`, we recover **X**. C’s first answer was wrong.

<details>
<summary>Why five questions can do the work of six</summary>

Count one binary reply per question. With a fixed list of questions and readers, each reader alone must distinguish all four possible placements. Otherwise two placements that look the same to one reader could produce an identical transcript. One of the other readers answers as in the first placement, the other as in the second. Either could be the unreliable one.

Each reader therefore needs at least two questions on a fixed list. Six suffice. For example, have each reader answer both XY and XZ and take the majority on each question.

Even with questions chosen along the way, four cannot guarantee a solution. Pad any shorter run to four with ignored questions. For each placement there are at least five distinct reply strings, one with no errors and four with just one error at a chosen step. They differ at the first step where one reply goes wrong. Four placements require at least 20 strings, but four replies allow only 16.

Our procedure uses three questions when the first replies agree with the table and five otherwise. It never asks the same pair twice.

</details>

## Remove the words. Keep the route.

Take the five replies `11000` from the example. Hide both of A’s replies. The transcript reads `?10?0`.

We can still tell what A said first. Asking a fourth question tells us that the first three replies had an even number of ones. So the first missing answer was `1`.

Now keep just one more fact. **B was asked last.** That means A’s fourth reply was opposite to B’s `1`. It was `0`. Without knowing who was asked last, `11010` would also fit, and the original place could have been Y.

Even a mistake can survive this way. Hide C’s reply in `11?00`. The fact that the questioning continued tells us C said `0`, although the correct answer was `1`.

Now hide B’s replies and keep B’s place at the end. Both `11000` and `11001` fit `1?00?`. The original place could be X or Z. There is no next reader to tell us what B said last.

But suppose someone **puts the minus sign back at X** using the result of this procedure. That edit settles the question. B’s last reply was `0`. The corrected catalogue has become a record of the conversation.

**Before promising that a reply can be withdrawn, try hiding it and replaying the decisions that followed.** Even a list of who was asked, alongside the other replies, can preserve what someone said.

<details>
<summary>Is this a quirk of the particular questions we chose?</summary>

Consider any deterministic procedure using the same readers, pair comparisons and bound of one unreliable reader. Require a correct answer within five questions, and within three whenever all replies are truthful. Suppose we see only the questions, their order, the readers and all replies except those of one reader. **Every missing reply before question five is determined. A missing fifth reply has exactly two possibilities.** Seeing which placement the procedure returned resolves the last ambiguity.

**Why the first three are recoverable.** Follow a truthful run for one placement. Each other placement must disagree with it on questions put to at least two distinct readers. Otherwise one unreliable reader could imitate this run from that other placement. Each pair comparison separates the true placement from exactly two of its three alternatives. That takes at least six disagreements in total, so we need all three questions. Each alternative disagrees exactly twice. In other words, each alternative agrees just once. The comparisons therefore use all three ways to split the places into pairs. Every two comparisons rule out one alternative together, so they must go to different readers.

This also covers adaptive choices. Both first replies are possible on truthful runs, and the second split must differ from the first. Hence all four two-reply prefixes occur truthfully. In every case the third question uses the remaining split. Rewrite each comparison using the side of its split containing X, flipping the reply when we switch sides. The resulting three bits, in table order, have an odd number of ones exactly when the procedure stops at three. The length therefore supplies the one missing bit.

**Why the last reader matters.** After a conflict, flipping any one of the three bits gives a different row of the table. Three placements remain, each implicating a different reader. The placement implicating the fourth respondent survives either answer. The other two must give opposite answers to the fourth comparison, or one branch leaves three possibilities for a single bit. Each branch now has two possible placements. Only the reader cleared in that branch can distinguish them reliably. Either remaining suspect could imitate the other case.

The two branches clear different readers, so the identity of the fifth respondent reveals the fourth reply. The fifth reply itself can go either way, one way for each remaining placement.

</details>

The inference depends on the rules. An extra question asked out of curiosity can change what the length tells us. And if A and B both rely on the same broken copy that points to W, they can turn the true row `111` into `001`. Our check would accept the wrong place. An accurate count of readers tells us little about how many independent copies they consulted.

## Try it offline

From the profile repository root, use Python 3.9 or later with SQLite support.

```sh
python acts/check_placement.py
python acts/check_placement.py "?10?0"
python acts/check_placement.py "?10?0" --last B
python acts/check_placement.py "1?00?" --last B
python acts/check_placement.py "1?00?" --last B --placed X
```

The last command adds the evidence of the edit. For the procedure in the example, the program tries all four original placements, checks all 20 complete reply histories and hides each reader’s replies in turn. All omissions are simulated in memory.

[What a missing report can tell us](missing.md) · [Did the withdrawal change the action?](withdrawal.md) · [All notes](README.md)
