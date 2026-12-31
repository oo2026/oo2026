# What can a missing report still tell us?

Suppose three readers each use three converters to import the names [`0`](https://github.com/oo2026/0) and [`-0`](https://github.com/oo2026/-0). Each test starts with fresh copies of the two names. A pairing passes if the names remain distinct.

Six tests were planned. Five reports survive.

| Reader | Converter A | Converter B | Converter C |
| :--- | :---: | :---: | :---: |
| Ada | Pass | Pass | · |
| Bo | · | Pass | Pass |
| Cy | Pass | · | ? |

A dot means no test was planned. The question mark means the report is unavailable. **Can we tell whether all nine pairings would pass?**

Here are two answers to the same table. Both depend on how we think the readers and tools work. The names and reports in the table are fictional.

## If settings are shared

Each reader has a fixed choice of whether to keep the sign. Each converter has its own fixed choice. A pairing preserves the distinction exactly when both keep it. Assume accurate reports and unchanged settings throughout.

Cy passed with A. Bo passed with C. Those two reports tell us that Cy and C both keep the sign. Together they force a pass at the missing position. In fact every row and column contains a pass, so all nine pairings must pass.

Now imagine that the missing report turns up and says **Fail**. The same two surviving reports that supported our inference would now help refute the model. Cy with A, Bo with C and Cy with C give a contradiction in just three cells. The contradiction alone cannot tell us whether a report was wrong, a setting changed, or our assumptions were too strong.

## If one pairing can behave differently

Allow a single otherwise successful pairing to drop the sign. Perhaps one reader has a local import rule for one converter. All five surviving reports fit both of these worlds.

- Every pairing passes.
- Only Cy with C fails.

The answer is now **undetermined**. Even eight passes would leave room for a failure in the ninth cell. If we learn that Cy with C failed, the answer becomes **no** under this model.

This is one way that [removing a record](withdrawal.md) and never making it can have different histories yet leave the same evidence for a particular decision. Here we deliberately give no evidential weight to the reason a report is missing. A known rule such as “withdraw only failed reports” would change the inference.

## How many reports should be planned?

Suppose there are $m$ readers and $n$ converters. Choose the pairs in advance, at most one report per pair. Each report gives just its local verdict. We want to decide whether every pairing passes, for every allowed setting, even after any $r$ reports go missing. This includes the case where none go missing.

Under the shared rule, the exact minimum is

$$
(r+1)\max(m,n) \qquad \text{if } r < \min(m,n).
$$

Otherwise even the full table cannot guarantee an answer.

**Necessity.** Every row needs at least $r+1$ planned reports. Otherwise all of its reports could go missing. An entirely successful table and a table where only that reader discards the sign would then agree everywhere we can see. The same argument applies to each column. Counting from the larger side gives the bound.

**Construction.** Give the smaller side cyclic numbers starting at zero. For each member of the larger side, choose $r+1$ consecutive partners, moving the starting position forward by one each time. Each member of either side has at least $r+1$ partners. After the losses, a surviving failure settles the question. If every surviving report passes, each row and column still has a witness. The opening table uses this construction with $r=1$.

With one possible local failure, we need all $mn$ reports when $r=0$. With even one possible loss there is no guaranteed answer. These limits assume the given format. A fresh experiment, an independent end-to-end test or a report that includes other evidence changes what can be known.

## Try a different history

Run the [offline program](check_missing.py) from the root of a copy of the profile repository with Python 3.9 or later. Supply one string per row. Use `1` for pass, `0` for fail, `.` for an unplanned test and `?` for an unavailable report.

```sh
python acts/check_missing.py "11." ".11" "1.?"
python acts/check_missing.py "11." ".11" "1.0"
python acts/check_missing.py "11." ".11" "?.?"
python acts/check_missing.py --check
```

| Change | Shared settings | One local failure allowed |
| --- | --- | --- |
| Opening table | Yes | Undetermined |
| The missing report says fail | Incompatible | No |
| Both of Cy's reports disappear | Undetermined | Undetermined |

The last example matters if one participant can withdraw all their reports at once. A guarantee against a single missing report does not cover the loss of an entire row.

The program checks consistency before giving a verdict. A failed cell whose row and column each have a pass requires a local exception. Counting these cells suffices. Set each reader and converter with a witnessed pass to keep the sign, and let all others drop it. This realizes every reported result once the required exceptions are applied. The offline check independently enumerates possible complete tables, partial observations and reporting plans on grids up to three by three.

Predicting a missing verdict under an assumption gives no access to the original report, the author's reasons, or permission to republish it. The most useful thing to keep alongside a conclusion may be the assumption that would make it fail.

[Try the original name experiment](continue.md) · [All notes](README.md)
