# Which lookup erases the difference?

A reader sees a request, acts on it and takes it down. A second reader wants to know whether the request changed anything. **Looking up the very entry they care about can make the answer disappear.**

Try this with three index cards. The names and IDs come from the [recorded lookups](evidence/recovery/by-id.json). The readers, the request and the tray are fictional.

| Card | Name | Repository ID |
| :---: | :---: | ---: |
| A | `0` | 1519288090 |
| B | `-0` | 1519288620 |
| C | `0-` | 1519287285 |

The tray holds two cards. The card used less recently sits on the left. When you look up a card in the tray, move it to the right. That's a **hit**. If the card is missing, return the left card to the catalogue and put the requested card on the right. That's a **miss**. The ID you read is correct either way.

## Two histories of the same cards

Start with `A B`. The first reader routinely checks the more recently used card, B. If they see a note asking them to check the older card instead, they read A. The note is gone before the next reader arrives.

The second reader can look up cards by name and tell a hit from a miss. They cannot see the order in the tray. They need C and then A. Will they have to fetch A from the catalogue?

| History | Tray at handoff | After looking up C | Looking up A |
| --- | :---: | :---: | :---: |
| No note was written | `A B` | `B C` | Miss |
| Reader saw the note before removal | `B A` | `A C` | Hit |

Both trays held the same two IDs at handoff. In both histories, the first reader made two initial loads and one hit. **The order saved the second reader a trip.**

Now let someone check A just before the second reader starts. The check is a hit in both histories. It leaves both trays in the order `B A`. From here on, any identical sequence of lookups gives identical results. Checking B first also merges the histories, this time at `A B`.

So if you want to study what happens on the route `C A`, keep the results of those two lookups. An extra check at the front changes the experiment.

## Can the next reader tell that a note existed?

Try both starting orders, `A B` and `B A`, with equal weight. Decide independently by a fair coin whether to post the note. With B on the left, the note costs the second reader an extra trip.

| Starting order | A after C, no note | A after C, note seen |
| :---: | :---: | :---: |
| `A B` | Miss | Hit |
| `B A` | Hit | Miss |

On this route the note changes the result in **every matched pair**. Yet a hit occurs half the time in each column. Even a reader free to choose the next lookup after each answer cannot improve on a coin toss at guessing whether the note existed. Each column hands them the same two possible tray orders with the same probabilities. This assumes they have no other clues.

One more bit would settle the question on this route. If you knew which card was older **before** the first reader acted, you could use the table to pick the right column. Checking the cards at handoff cannot supply that bit.

Now change two rules. The first reader already checks the older card as a matter of routine. Someone who knows the starting order posts the same request whenever A is older and stays silent otherwise. On the route `C A`, A is a hit **if and only if** the note was posted. Yet the reader would do the same work if the publisher always stayed silent.

## Try another route

Run [the offline experiment](check_tray.py) from the profile repository root with Python 3.9 or later.

```sh
python acts/check_tray.py
python acts/check_tray.py CA ACA CCCB
```

The program uses a two-entry Python cache. It prints one letter per lookup, `H` for a hit and `M` for a miss. It checks all 1,093 routes of length zero through six. For a known starting order, 358 give different hit and miss records in the first experiment.

A route of any length distinguishes the two histories exactly when it begins with C and eventually asks for A or B. The first C leaves a different survivor in each tray. More lookups of C leave that survivor alone. The first A or B then reveals which card survived.

[Did the withdrawal change the action?](withdrawal.md) · [What remains of an act?](overview.md) · [All notes](README.md)
