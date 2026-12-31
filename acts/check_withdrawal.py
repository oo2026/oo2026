"""Check local message counts for a finite withdrawal model. Offline, Python 3.9+."""

from itertools import product


def check(condition, message):
    if not condition:
        raise ValueError(message)


def visit(history, keep_copy):
    """A is the default. The recommendation, when present, is B."""
    choice = "A"
    for event in history:
        if event == "recommend B":
            choice = "B"
        elif event == "notice" or (event == "gone" and not keep_copy):
            choice = "A"
    return choice


def example():
    histories = [(), ("recommend B",), ("recommend B", "gone"),
                 ("recommend B", "gone", "notice")]
    answers = [tuple(visit(h, keep) for h in histories) for keep in (True, False)]
    check(answers == [("A", "B", "B", "A"), ("A", "B", "A", "A")], "visit example")
    print("Never, kept, silently removed, removed with notice")
    print("Retain until notice:", *answers[0])
    print("Discard when gone:  ", *answers[1])


def enumerate_contexts(q, path, alternatives):
    """Classify each local rule by the answer for every fixed choice of other rules."""
    length = len(path) - 1
    states = range(q)
    stages = [
        [f for f in product(states, repeat=q) if f[a] == b]
        for a, b in zip(path, path[1:])
    ]
    # For a fixed stage and rule, the remaining rules occur in the same
    # lexicographic order as for every other rule at that stage.
    signatures = [[bytearray() for f in stage] for stage in stages]
    checked = 0
    for choices in product(*(range(len(stage)) for stage in stages)):
        for start in alternatives:
            x = start
            for stage, index in zip(stages, choices):
                x = stage[index][x]
            answer = int(x != path[-1])
            for row, index in zip(signatures, choices):
                row[index].append(answer)
            checked += 1

    counts = []
    for i, stage in enumerate(stages):
        inputs = alternatives if i == 0 else [x for x in states if x != path[i]]
        last = (i == length - 1)
        pairs = set()
        for f, signature in zip(stage, signatures[i]):
            note = tuple((f[x] != path[-1]) if last else f[x] for x in inputs)
            pairs.add((bytes(signature), note))
        behaviors = {sig for sig, note in pairs}
        notes = {note for sig, note in pairs}
        # Same note iff same answers across all contexts. Counting only the
        # number of classes would miss a wrong assignment of rules to classes.
        check(len(pairs) == len(behaviors) == len(notes), (q, path, alternatives, i))
        expected = (2 if last else q) ** len(inputs)
        check(len(behaviors) == expected, "unexpected number of messages")
        counts.append(len(behaviors))
    return counts, checked


def main():
    example()
    total = 0
    # Two actual paths per length. For each path try sets of alternatives
    # of every size from one through q-1. The paper example uses one.
    for q, maximum in ((2, 6), (3, 4), (4, 3)):
        for length in range(1, maximum + 1):
            paths = [[0] * (length + 1), [(i + 1) % q for i in range(length + 1)]]
            for path in paths:
                for size in range(1, q):
                    alternatives = [(path[0] + i) % q for i in range(1, size + 1)]
                    counts, checks = enumerate_contexts(q, path, alternatives)
                    if length == 3 and path[0] == 0 and size == 1:
                        print(q, "states, one alternative, local message counts:", counts)
                    total += checks
    print("Rule tuples and alternative starts checked:", total)


if __name__ == "__main__":
    main()
