# Did the withdrawal change the action?

Imagine a reading list with a single recommendation. A visitor normally takes route **A**. A note recommends **B**. The visitor copies the recommendation before the note disappears. Hours later a message arrives saying the recommendation has been withdrawn. The visitor takes **A**.

Someone who saw only the empty page and the final choice might think that nothing happened. To test that inference, change one event at a time.

| History | What the visitor sees | Final choice under the rule below |
| --- | --- | :---: |
| Never published | No recommendation | A |
| Still published | B remains on the page | B |
| Removed silently | B disappears after the visit | B |
| Removed with notice | B disappears, then the message arrives | A |

The visitor follows a saved recommendation until explicitly told it was withdrawn. With that rule, **the notice changed the choice even though the whole episode left the same final choice as never publishing**. Another visitor discards a copy as soon as the page goes blank. Both visitors saw the same events and ended at A. Only the first would have chosen B in the absence of the message.

This is a thought experiment. No file was removed from the [original repositories](README.md). A message announcing a withdrawal is a separate action in the model. Nothing here assumes a platform sends such a message.

## What would a future reader need?

Compare two runs that differ at one point. One receives the notice. The other experiences the same disappearance without the notice. Hold the later decision rules and external inputs fixed. Suppose we know the state at that point in both runs. How much extra information must the people or programs downstream have saved for us to tell whether the **final** actions differ?

Consider three stages with three possible states at each boundary. Even with the entire actual path written down, one yes-or-no answer from each stage need not suffice. Here is the smallest number of distinct messages each stage needs if it must leave its own independent note.

| Stage | What its note must distinguish | Possible messages | Fixed bits |
| --- | --- | ---: | ---: |
| First | Where the one alternative input goes | 3 | 2 |
| Middle | Where each of the two off-path inputs goes | 9 | 4 |
| Last | Which off-path inputs would yield the actual final action | 4 | 2 |

The distinction matters for a system of agents. A person designing the last stage can discard some details. An earlier agent may have no idea which distinctions a later one will use.

## A finite result

Each stage is an arbitrary deterministic function on a set of $q$ states, with $q$ at least two. The states include everything passed to the next stage. The public record is the path $a_0, a_1, \ldots, a_L$ actually taken, so $f_i(a_{i-1})=a_i$. Fix one alternative starting state $b_0$ distinct from $a_0$. Applying the same functions to it gives the alternative path $b_i=f_i(b_{i-1})$.

The reader asks only whether $b_L$ differs from $a_L$. Each stage leaves one message computed from its own function, its position, the public path and the specified alternative input. The writers cannot consult each other's functions or messages. The reader sees all the messages. We require an exact answer for every choice of functions consistent with the public path.

For at least two stages the minimum message counts, **simultaneously attainable**, are

$$
q \quad\text{at the first stage},\qquad
q^{q-1} \quad\text{at each interior stage},\qquad
2^{q-1} \quad\text{at the last stage}.
$$

With a single stage there are just two messages. The writer can answer the question directly.

**Why these suffice.** Record the first alternative output. At an interior stage, record the output for each input other than the observed one. The observed output is already known. At the last stage, record a bit per unobserved input saying whether it gives the observed final action. Following the alternative path now determines the answer. Once the paths meet they stay together.

**Why fewer can fail.** At an interior stage any off-path input can be reached by choosing the preceding functions appropriately. If two tables disagree on that input but leave the same message, fix a common continuation that makes one output end at the actual final state and the other end elsewhere. This is possible even if one output is already on the actual path. If both are off the path, send one back to the path and keep the other apart. All remaining stages can preserve the distinction. The reader sees identical records but would have to answer differently.

The same continuation argument separates all $q$ possible outputs at the first stage. At the last stage any two different bit patterns disagree on a reachable input, so the preceding stages can expose that difference. This proves the lower bounds.

## When the cost changes

With two states, one bit per stage works. A function on two states either preserves a distinction or collapses it. With three states, the maps given by the output lists `[0, 0, 2]` and `[0, 1, 2]` are both nonconstant. They agree on the actual input `0`. Only one preserves its distinction from `1`.

If the participants can run the alternative together, each can simply pass the alternative state to the next. If only the final answer is wanted, the last participant can then save one bit. The larger counts above arise from requiring **independent notes** that will work with every compatible context. They do not measure the information needed to identify a person, establish intent, or reconstruct an arbitrary history.

This also gives a reason to be careful about what we ask others to publish. For an interior stage, a universally useful independent note can reveal the entire decision table when combined with the public path. For a specific question, a controlled replay can leave far less behind.

## Repeat or challenge the calculation

Run `python acts/check_withdrawal.py` from the profile repository root with Python 3.9 or later. The [offline experiment](check_withdrawal.py) compares two local rules by placing them in every possible surrounding context for each test case. It checks whether the resulting distinctions agree exactly with the proposed notes. It also checks sets of alternative inputs of every size from one through $q-1$. With $k$ possible alternatives, the first writer records $k$ outputs, so the first count becomes $q^k$ for a chain of length at least two. For one stage it becomes $2^k$. The other counts stay the same because even one alternative can reach any off-path state. The finite checks illustrate the proof and test its edge cases.

What changes if the later programs are restricted to a known family of decisions? A smaller set of possible continuations might let an earlier participant safely forget more.

[Identity under observation](identity.md) · [What remains of an act?](overview.md) · [All notes](README.md)
