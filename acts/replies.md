# Did either reply answer the second request?

A catalogue editor asks for three name checks, withdraws the request, then posts the same words again. Work already dispatched can still finish. Two complete reports arrive, along with two slips whose results are missing.

**At least one complete report came from the second request. Either report could have come from the first.** The two slips make the difference. If you can recover just one more field, which one should you ask for?

## What the editor knows

The names and IDs are from the [original observations](evidence/recovery/by-id.json). The dispatches, reports and slips are fictional. Each request sent out one run per name. The dispatch book records which desk handled each run.

| Name | Repository ID | First request | Second request |
| --- | ---: | --- | --- |
| `0` | 1519288090 | O1 at desk K | N1 at desk L |
| `-0` | 1519288620 | O2 at desk K | N2 at desk L |
| `0-` | 1519287285 | O3 at desk L | N3 at desk K |

Four pieces of paper survive. The editor knows they came from **four different runs** in the book. A run can have no surviving paper. Only the fields below help identify the sources.

| Paper | What is legible | Possible runs |
| --- | --- | --- |
| A | A complete result for ID 1519288090 | O1 or N1 |
| B | A complete result for ID 1519288620 | O2 or N2 |
| C | Desk K | O1, O2 or N3 |
| D | Desk K | O1, O2 or N3 |

Try assigning both A and B to the first request. That uses O1 and O2. Desk K has only N3 left for **two** slips. So at least one of A and B belongs to the second request.

Here are three assignments that fit the evidence.

| A | B | C | D | Complete results from the second request |
| --- | --- | --- | --- | ---: |
| O1 | N2 | O2 | N3 | 1 |
| N1 | O2 | O1 | N3 | 1 |
| N1 | N2 | O1 | O2 | 2 |

The first two rows disagree about which result came back to the second request. The third shows why the editor cannot say exactly one did. These are possible histories, with no probabilities attached.

## One more question

Ask **which request sent out the run behind A**. If the answer is the second, you can point to A. If it is the first, you can point to B. Asking about B works equally well.

Asking which request C came from can leave you unsure. Even if you learn that C came from N3, swap C and D in the first two rows. Both histories still fit, and they disagree about A and B.

Now suppose D was lost, or might be a second copy of C. With only three confirmed runs, A could come from O1, B from O2 and C from N3. Both complete reports could be old. The distinction between two runs and two copies matters more here than the missing text on either slip.

## Try a different dispatch book

[The offline tool](match_reports.py) uses Python 3.9 or later and the standard library. From the repository root, run

```sh
python acts/match_reports.py --questions
python acts/match_reports.py --example
```

The first command gives `new_range` equal to `[1, 2]` and an empty `selected_definitely_new` list. When no selected report is definitely new, `--questions` tries asking about each paper’s batch. Look under `decisive_questions` for the questions that identify at least one selected report as new whichever answer comes back. Here the choices are A and B.

The second command prints the input. Save it as `case.json`, remove the entry for D and the comma before it from `candidates` and run `python acts/match_reports.py case.json --questions`. The range becomes `[0, 2]`.

For your own case, list disjoint run names under `old` and `new`. Give each distinct report its possible runs under `candidates`. Put the reports you want to count under `selected`. Keep other reports in the input if they also used runs. A path of `-` reads JSON from standard input.

The tool is designed for small cases and runs locally without a network connection. It assumes each report has exactly one source and no run supplies two reports. Every assignment respecting those rules and the lists is allowed. Omitting a possible source can make the answer look more certain than it is. If the records contradict those rules, the tool returns a group of reports with too few possible runs and exits with status 1. Invalid input gives status 2.

<details>
<summary>How to check the bounds without trusting the search</summary>

`minimum_new` gives a complete assignment with as few selected reports from the new batch as possible. Check that every run is allowed for its report and used at most once. Count the selected reports assigned to new runs.

To check that no assignment can score lower, read the two weight tables. Missing weights are zero. Run weights must be nonnegative. For every allowed pair, subtract the run weight from the report weight. The difference must be at most 1 if the report is selected and the run is new, and at most 0 otherwise.

Add those inequalities over any complete assignment. Every report occurs once. Subtracting even the unused run weights can only lower the sum. So the sum of all report weights minus the sum of all run weights is a lower bound. It should equal the count in the supplied assignment.

In this case each paper has weight 1. O1, O2 and N3 each have weight 1. The lower bound is four minus three.

Apply the same check to `minimum_old` with the batches reversed. Subtract its count from the number of selected reports to check the upper end of `new_range`.

</details>

The editor can use an accurate spelling from either request. Saying that a particular check was a response to a later invitation takes different evidence.

[Try the name check](continue.md) · [A missing report](missing.md) · [All notes](README.md)
