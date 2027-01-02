# Did the wrong name reach the press?

A printer sees a note recommending `0`. The note disappears. The editor’s ledger records a verified answer, `-0`, without an arrival time. Did the printer catch the mistake on a trial sheet, or did a whole run go out with the wrong name?

We can double the number of misprints without changing a single entry in the ledger of names. **A second print job gives the difference away.**

Both [names](continue.md) identify real repositories. The print shop, its orders and its costs are fictional. The experiment runs offline.

## Two jobs, one early slot

Each order has a **main** job that needs one of the two names and a **spare** job whose page count the printer already knows. The editor needs both answers. There is room for one slip on the early trip. Only the name can still help on the late trip.

| What happens at the press | Early slip | Late slip |
| --- | --- | --- |
| The printer misses the note and looks up the order | Main | None |
| A trial catches the error before printing | Main | None |
| An inspection catches the error after printing | Spare | Corrected main |
| The printer follows the note and catches no error | Spare | None |

The printer can send only verified answers. A scanner sometimes flags a wrong name and never flags a correct one. With only two names, an alarm settles the question. A quiet scan leaves the printer uncertain. On a quiet trial, the printer sticks with the note. An inspection of the finished batch comes too late to fix the print or catch the early trip.

Each trip succeeds four times in five. The early slip travels in a closed pocket. **Swapping the slip inside the pocket leaves that trip’s outcome unchanged.** We’ll break this assumption below.

## Four counts to keep

Count each order at most once per column. **Early** counts arrivals on the first trip. **Main** and **Spare** count orders where the name and the page count arrive, respectively, by the end. **Any** counts orders with at least one answer, even if both arrive.

| 250 orders per run | Early | Main | Spare | Any |
| --- | ---: | ---: | ---: | ---: |
| Scan a trial sheet | 200 | 56 | 144 | 200 |
| Inspect the printed sheet | 200 | 56 | 160 | 200 |
| Inspect the printed sheet, shift the late trip | 200 | 56 | 160 | 204 |

In every row, 24 of the 56 main replies say `-0`. In the first two runs, the names and blanks agree **in all 250 positions**. Yet the press makes 20 mistakes in the first run and 40 in the second.

<details>
<summary>Deal the 250 orders yourself</summary>

Fix the note at `0`. When the printer sees the note, run one scan at the stage named in the table. Take all 5 × 5 × 2 × 5 combinations. The first draw says whether the note reaches the printer before it disappears (four hits in five). The second sets the required name (one `-0` in five). A coin says whether a mismatch would light the scanner. The last draw selects a travel slot from 0 through 4. Keep the draws fixed across runs.

The early trip fails in slot 0. The late trip fails in slot 0 for the first two runs and slot 1 for the third. When both trips share a fate, moving the scan from the trial to the printed sheet moves a detected correction from the early trip to the late one. The editor receives exactly the same main answer either way. The early pocket now has room for the spare.

</details>

## Which answers depended on the note?

Imagine never sending the note. The printer would always look up the main answer and put it in the early pocket. Hold the order and the travel slots fixed.

| What to count | Calculation | Three runs, in order |
| --- | --- | --- |
| Corrections received after a misprint | Main + Spare − Early | 0, 16, 16 |
| Main replies that would otherwise have been missing | Any − Early | 0, 0, 4 |
| Main replies lost because of the note | Any − Main | 144, 144, 148 |

The first calculation counts every delivered slip and subtracts the early arrivals. Only corrections travel late. This settles the opening puzzle whenever both answers arrive on one order. The spare took the early pocket, so the printer discovered the wrong name after printing.

For the second, set aside all orders with an early arrival. Each of them would have received the main answer without the note. In every remaining order with an answer, the late correction got through when the early pocket failed. Those are the gains.

For the third, an order with an answer but no main reply received the spare alone. That very pocket would have brought the main answer. Those are the losses.

So in the middle run the printer used the note and sent back 16 corrections that arrived. **All 16 answers would have arrived anyway.** In the last run, four needed the change of trip. A desk can tally the four columns without saving names or a list of who saw the note. The totals alone leave the identities of those four orders open.

## Try to break the inference

Suppose the early pocket fails in slot 0 when carrying the main answer and in slot 1 when carrying the spare. Let the late trip fail in slot 0. The four totals still read **200, 56, 160, 204**, exactly as in the last row. But now every delivered late answer would have arrived in the early pocket carrying the main answer. The true gain is zero.

Each trip still succeeds four times in five. Equal rates alone cannot justify the calculation.

<details>
<summary>Why would the printer pay to send a correction?</summary>

Suppose the printer wants to minimize expected costs on each assigned order. A misprint costs 20 credits. A full lookup costs 7. A delivered main reply saves the printer 5 credits of later work, a delivered spare reply saves 2, and sending late costs 3. The printer cannot see the travel slot or get a delivery confirmation before dispatch.

With the main answer ready, sending it early is worth 4 in expectation. Sending the spare early and the main answer late is worth 1.6 + 1. A duplicate of the main answer can help only if the first trip fails, too rarely to recover its cost.

Before seeing a tip, the two names are equally likely. Either name can be recommended and each recommendation is right four times in five. The printer may try either name on one trial sheet, look up the order before committing to print, and inspect the finished batch. Each scan independently detects a mismatch half the time. Inspecting the finished batch costs 0.08.

With an untested tip, inspection enables a late correction on one order in ten. Each attempt is worth 0.8 × 5 − 3 = 1. The expected saving of 0.10 covers the inspection fee. After a quiet trial of the recommended name, the chance of an error is only 1 in 9. Another scan earns just 1/18 in expectation.

The [calculation](check_press.py) compares looking up the order, trying either name on a trial sheet and going straight to print. With a tip, a trial price of 2 leads to a trial and a price of 3 leads to inspection after printing. Without the tip, lookup wins at both prices.

A lookup leaves a net cost of 7 − 4 = 3. When the tip reaches the printer, the expected net cost falls to 2.16 with the cheaper trial, or to 2.38 with the dearer one. The printer saves work even as the editor receives fewer names.

</details>

## Run the check

From the profile repository root, use Python 3.9 or later.

```sh
python acts/check_press.py
python acts/check_press.py 250 200 56 160 204
```

The optional inputs are the number of orders followed by Early, Main, Spare and Any. The output gives the counts of delivered corrections after printing, main replies gained and main replies lost. The program rejects impossible counts. It cannot verify how a pocket would have travelled. With no inputs it also compares the formulas with direct replays for every combination of observable cases through eight orders.

[The check changed zero rows. Did it matter?](recheck.md) · [All notes](README.md)
