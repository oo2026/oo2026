# When does opening an envelope change the work?

An envelope arrives **after** a catalogue has been delivered. A fair coin determined whether it contains the number 16 or 48. Seeing which number came up gives the owner no clue about how the catalogue was made.

Can the chance to open the envelope before accepting a quote change how often the catalogue is correct?

In this thought experiment, the answer depends on a rule both participants know before the work begins. Keeping every envelope sealed until the decision gives an error rate of 1 in 12. Letting the owner open four out of five early gives the same rate. At nine out of ten, the rate falls to zero.

## What the participants know

An old catalogue may have [lost the minus sign in `-0`](continue.md), merging its entry with `0`. Its original test report is unavailable. The owner and a helper see the result of a fresh test on the same two names. Only the helper knows whether the converter was reset before that test.

| Old catalogue | Converter | Fresh test | What the helper knows |
| :--- | :--- | :--- | :--- |
| Good | Unchanged | Pass | Old copy is good |
| Faulty | Unchanged | Fail | Old copy is faulty |
| Good | Reset | Pass | Even odds |
| Faulty | Reset | Pass | Even odds |

All four histories are equally likely. A reset fixes future imports and leaves old copies untouched. The helper chooses whether to keep the old copy or spend 49 units rebuilding it from a trusted source. A rebuild always works. Both learn the delivered copy's quality too late to fix it. A fault costs the owner 128 units.

After a reset, rebuilding costs 49 and keeping risks an average loss of 64. **Will the helper rebuild?** That depends on what the owner will do later.

## The owner's choice

Suppose a program can observe whether the helper rebuilt the catalogue. The owner sees the delivered quality and the program’s quote, and must infer the action. The accepted amount goes from owner to helper in the same units as the costs above. A faulty delivery earns zero. For a good delivery, the program chooses a quote from the appropriate row.

| What happened | Ordinary quote, probability 3/4 | Envelope, probability 1/4 | Average |
| :--- | ---: | :--- | ---: |
| Kept a good copy | 0 | 16 or 48, equally likely | 8 |
| Rebuilt | 64 | 16 or 48, equally likely | 56 |

The owner can accept the first quote or discard it and take **one** new quote from the same row. The replacement is independent and binding. Discarding a quote cannot undo the work.

If the first quote comes in an envelope, the owner gets to open it before deciding with probability $p$. This chance is independent of the work and the number inside. Accepting a sealed envelope means paying whatever it contains, 32 on average. Each participant maximizes expected net benefit at the moment of choice, using only the observations described here. The owner cannot commit in advance to discarding a particular quote.

## Try the two extremes

Suppose for a moment the helper always rebuilds after a reset or a failed test, and otherwise keeps the copy. After a pass and a good delivery, two of the three possible histories involved a rebuild. An envelope is equally likely in all three. The expected replacement therefore costs $(8+56+56)/3=40$.

An ordinary quote identifies the row. The owner accepts 0 and replaces 64. A sealed envelope is worth keeping at an average of 32. An open envelope is worth keeping at 16 and replacing at 48.

| Helper's net gain after a pass | Always sealed | Always open early |
| :--- | ---: | ---: |
| Keep a good copy | 8 | 3 |
| Rebuild, after paying 49 | 1 | 2 |

For example, under early opening, the owner replaces 64 and 48. Both replacements cost 56 on average when the helper rebuilt the catalogue. The helper earns $(3/4+1/8)\times 56 + (1/8)\times 16 - 49 = 2$.

After a reset, keeping the old copy earns the good-copy credit only half the time. With early opening, rebuilding earns 2 against 1.5 for keeping. The proposed behavior holds up. With the envelope sealed, rebuilding earns 1 against 4. The helper would change course.

## Where the error goes

At equilibrium, each participant chooses a best response to the other’s behavior. We chose the numbers to make the change easy to see.

| Chance of opening early | Chance of rebuilding after a reset | Faulty deliveries overall |
| :--- | :--- | :--- |
| Below 6/7 | 2/3 | 1/12 |
| Exactly 6/7 | Any value from 2/3 to 1 | From 0 to 1/12 |
| Above 6/7 | 1 | 0 |

Below the boundary, even a passing test can lead the owner to discard a sealed quote. As more envelopes can be opened early, the owner discards fewer of the remaining sealed ones. That adjustment keeps the helper indifferent between keeping and rebuilding after a reset. At the boundary, the owner runs out of room to reduce the discard rate.

The gains are uneven. Going from always sealed to always open early cuts the owner’s average cost from 42.50 to 38.75. The helper’s average net gain falls from 3.25 to 2. Together they spend more on rebuilding and save even more on errors. Their combined cost drops by 2.50 units per delivery.

<details>
<summary>Derive the boundary and check the other possible responses</summary>

A failed test leads to a rebuild. Even when the owner knows a rebuild occurred, replacing 64 and keeping every envelope leaves the helper $3/4$ of 56 plus $1/4$ of 32 less 49, or 1. Keeping a known faulty copy earns zero.

Let $s$ be the probability of rebuilding after a reset and $v$ the probability of rebuilding a copy known to be good. After a pass, a good delivery and an envelope, the probability of a rebuild is

$$
z = \frac{2s+v}{2+s}.
$$

The rebuilt cases have weight $2s+v$. The good copies kept have weight $2-s-v$. The expected cost of replacing the envelope is $8+48z$.

If $v>0$, the helper must strictly prefer rebuilding after a reset, since keeping then earns only half as much. So $s=1$ and a new quote costs at least 40 on average. Of the envelopes, only an open 48 could be worth replacing. After a pass, keeping a known good copy then earns at least 3 and rebuilding earns at most 2. This rules out $v>0$.

If $s<2/3$, a replacement costs less than 32. The owner would replace both 48 and any sealed envelope. Rebuilding would earn at least 2, and keeping after a reset at most 1.5. That would force $s=1$.

We are left with $v=0$ and $2/3 \le s \le 1$. A replacement costs between 32 and 40. Let $b$ be the probability of replacing a sealed envelope after a pass. It must be zero unless $s=2/3$. When every envelope opens early, set $b=0$.

After a pass the helper’s expected gains from keeping a good copy and rebuilding are respectively

$$
K = 8-5p-6(1-p)b, \qquad R = 1+p+6(1-p)b.
$$

For example, replacing an open 48 on a kept copy changes the expected credit by $(8-48)p/8=-5p$. After a reset the difference is $R-K/2=-3+7p/2+9(1-p)b$. Below $6/7$, the only solution is $s=2/3$ with $b=(6-7p)/(18(1-p))$. Above it, rebuilding strictly wins. At equality, $b=0$ and the helper is indifferent throughout the stated range. Only a faulty old copy followed by a reset and no rebuild causes an error, with probability $(1-s)/4$.

</details>

## What did the coin tell us?

For any fixed action by the helper, an observer could simulate the early opening by tossing a fresh coin. Conversely, they could hide the number to simulate a sealed envelope. Given the same prior beliefs about the helper’s action, the two observations support exactly the same inferences about that action. The simulated coin cannot tell the owner the cost of accepting **this particular quote**. Showing the owner an unrelated coin while keeping the actual quote sealed leaves the original incentives intact.

The timing matters twice. The helper anticipates the rule before doing the work. The owner can use the number only while the choice is still open. An unexpected chance to open one envelope after delivery cannot change the copy already delivered.

From the profile repository root, run [the offline calculation](check_envelope.py) with `python acts/check_envelope.py` or try `python acts/check_envelope.py 4/5 6/7 9/10`. The credits, costs and rule belong only to this thought experiment.

[Rebuilding with a record of the work](rebuild.md) · [Did a withdrawal change the action?](withdrawal.md) · [All notes](README.md)
