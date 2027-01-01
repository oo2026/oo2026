"""Match distinct reports to runs. Offline, Python 3.9+, standard library only."""

import argparse
import json
import sys
from pathlib import Path


EXAMPLE = {
    "old": ["O1", "O2", "O3"],
    "new": ["N1", "N2", "N3"],
    "candidates": {
        "A": ["O1", "N1"],
        "B": ["O2", "N2"],
        "C": ["O1", "O2", "N3"],
        "D": ["O1", "O2", "N3"],
    },
    "selected": ["A", "B"],
}


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Repeated key in a JSON object")
    return result


def names(seq):
    if not isinstance(seq, list) or not all(isinstance(x, str) and x.strip() for x in seq):
        raise ValueError("Use arrays of nonblank strings for names")
    if len(seq) != len(set(seq)):
        raise ValueError("Repeated name in an array")
    return set(seq)


def validate(data):
    if not isinstance(data, dict) or data.keys() != EXAMPLE.keys():
        raise ValueError("Expected old, new, candidates and selected")
    old, new = names(data["old"]), names(data["new"])
    if old & new:
        raise ValueError("A run cannot appear in both batches")
    edges = data["candidates"]
    if not isinstance(edges, dict):
        raise ValueError("candidates must map each report name to an array of run names")
    if not names(data["selected"]) <= names(list(edges)):
        raise ValueError("Unknown selected report")
    for options in edges.values():
        if not names(options) <= old | new:
            raise ValueError("Unknown candidate run")


def minimum(edges, selected, batch):
    """Minimize selected reports matched into batch. Return a checkable bound."""
    costs = {r: {j: int(r in selected and j in batch) for j in jobs}
             for r, jobs in edges.items()}
    u = dict.fromkeys(edges, 0)
    v = dict.fromkeys({j for jobs in edges.values() for j in jobs}, 0)
    owner, match = {}, {}
    for root in edges:
        # Grow an alternating tree on edges where u[r] - v[j] equals cost.
        left, right = {root}, {}
        while True:
            step = min(((c - u[r] + v[j], r, j)
                        for r in left for j, c in costs[r].items() if j not in right),
                       default=None)
            if step is None:
                return {"conflict": {"reports": sorted(left), "runs": sorted(right)}}
            delta, source, j = step
            for r in left:
                u[r] += delta
            for job in right:
                v[job] += delta
            right[j] = source
            if j not in owner:
                break
            left.add(owner[j])
        # Reverse the path from a free run to the unmatched root report.
        while True:
            r = right[j]
            previous = match.get(r)
            match[r], owner[j] = j, r
            if r == root:
                break
            j = previous

    count = sum(costs[r][j] for r, j in match.items())
    if count != sum(u.values()) - sum(v.values()):
        raise RuntimeError("Assignment and bound disagree")
    return {"count": count, "assignment": match,
            "report_weights": {r: w for r, w in u.items() if w},
            "run_weights": {j: w for j, w in v.items() if w}}


def restrict(edges, report, batch):
    return {**edges, report: [j for j in edges[report] if j in batch]}


def possible(edges):
    return "conflict" not in minimum(edges, set(), set())


def forced(edges, selected, old):
    # Call only after verifying that at least one complete assignment exists.
    return sorted(r for r in selected if not possible(restrict(edges, r, old)))


def analyze(data, questions=False):
    validate(data)
    edges, selected = data["candidates"], set(data["selected"])
    old, new = set(data["old"]), set(data["new"])
    low = minimum(edges, selected, new)
    if "conflict" in low:
        return low
    other = minimum(edges, selected, old)
    must = forced(edges, selected, old)
    result = {"new_range": [low["count"], len(selected) - other["count"]],
              "selected_definitely_new": must, "minimum_new": low, "minimum_old": other}
    if questions and not must:
        answers = {}
        for r in edges:
            branches = {}
            for label, batch in (("old", old), ("new", new)):
                narrowed = restrict(edges, r, batch)
                if possible(narrowed):
                    branches[label] = forced(narrowed, selected, old)
            if len(branches) == 2 and all(branches.values()):
                answers[r] = branches
        result["decisive_questions"] = answers
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON path or - for stdin. Default is the example.")
    parser.add_argument("--example", action="store_true", help="Print the example input and exit")
    parser.add_argument("--questions", action="store_true",
                        help="Try every single old/new question on a small case")
    args = parser.parse_args()
    if args.example:
        if args.input or args.questions:
            parser.error("Use --example alone")
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    try:
        data = EXAMPLE
        if args.input:
            raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
            data = json.loads(raw, object_pairs_hook=unique_object)
        result = analyze(data, args.questions)
    except (ValueError, OSError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if "conflict" in result else 0


if __name__ == "__main__":
    sys.exit(main())
