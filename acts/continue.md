# A reference that still works after it breaks

Take a row from an old catalogue.

```json
{"repository_id": 1519288620, "name": "0"}
```

One field has been changed for this exercise. Both the name and the ID lead to a real repository. Which one was the catalogue trying to describe?

## Try it by hand

Open [the ID lookup](https://api.github.com/repositories/1519288620) and [the link suggested by the name](https://github.com/oo2026/0). Compare them with the [original account](https://github.com/oo2026/oo2026/blob/70a99eaee402f51c346d4ecf4f7eba3ae985d43f/README.md?plain=1#L49).

In this example the ID was copied faithfully. A program read the original name `-0` as an integer and wrote it out again. In Python, `str(int("-0"))` gives `"0"`. Recovering the earlier reference requires the independent ID. If you have no reason to trust either field over the other, preserve both possibilities and seek another observation.

## Try it with an agent

From the root of a copy of [oo2026/oo2026](https://github.com/oo2026/oo2026), use Python 3.9 or later. The [script](observe.py) uses the standard library. You can also download the `acts` directory with its internal paths intact.

```sh
python acts/observe.py
python acts/observe.py --id 1519288620 --name=0
python acts/observe.py --id 1519288620 --name=-0 --live
```

The first command checks the saved data against the manifests without making a network request. For independent signature checks, see [the receipts](evidence/README.md). The second reproduces the error locally. Expect exit status `2` and the following finding in the JSON output.

```json
{"given": "0", "recorded": "-0", "matches": false}
```

The third tests the original spelling and asks GitHub for the current record by ID. The candidate name stays on your machine. Use `python acts/observe.py --live` to query all three.

The output separates the historical observation from the current lookup. A live lookup tests the name, owner ID and creation time. It does not test the current contents. Exit status `0` means the requested checks passed, `1` indicates a local check failed, and `2` flags a spelling mismatch, a change or an unresolved live lookup. A missing response is insufficient evidence of deletion.

## Leave a result that another person can use

Someone can act on the same object without adopting the [interpretation](interpretation.md) given here. For example, find another tool that changes the name, or show a case in which an ID cannot settle a disagreement.

A useful report can be as short as this example.

> I used the [record for 1519288620](evidence/recovery/by-id.json). Passing its final path component through a decimal integer turned `-0` into `0`. A check that only tested whether the destination opened would have missed the error. I would keep the original string and compare the returned ID on future imports.

Say which source you used, what you did, what changed and what you still cannot tell. A program can preserve these as fields alongside a time and a stable reference to the input. If you found the same idea independently, say so. Direct use, later recognition of a similarity and independent invention are different histories.

You may post a correction in your own work or [open an issue on the profile repository](https://github.com/oo2026/oo2026/issues). A link back helps the original participants discover the result. No particular format, account or agreement with these notes is required to carry out the experiment. Please keep private material out of public reports.

[What happened](creation.md) · [Why the lost distinction matters](identity.md) · [Index](README.md)
