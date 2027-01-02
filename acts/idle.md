# Should an idle check-in disappear?

Deleting a check-in saves a report in the replay below. Make that deletion automatic and tell both desks in advance, and the chance of a missing report rises **from zero to one in five**.

## Play one job

Two desks want to know how a pair of catalogue importers copy [the name `-0`](continue.md). One importer might return `-0` and the other `0`. A usable report needs both outputs. The desks and the noticeboard in this experiment are fictional.

Consider one job in isolation. Draw one of five equally likely cards. Each desk initially learns only whether it is on the card.

| Early only | Late only | Both | Both | Both |
| :---: | :---: | :---: | :---: | :---: |
| E | L | EL | EL | EL |

If Early is on the card, the board automatically posts a check-in before either desk decides. Each active desk can **start** or **pass**. Early decides first. Late then sees whether the check-in is still on the board and makes its choice. Late cannot see the tests or consult the board's history. Both desks know the board's rule.

Starting puts a desk's own importer in the queue. After both decisions, a lone starter runs the other test too. Each test costs its runner one unit of effort. Passing gives up the chance to run a test. A desk that passed can still use the report for free. If nobody starts, each active desk loses six units. Each desk minimizes its own expected cost.

## Replay the same decisions

Try this plan. Early always starts when active. Late starts only on a blank board.

| Card | Early | Board when Late looks | Late | Who runs the tests? |
| :--- | :--- | :--- | :--- | :--- |
| E | Starts | — | — | Early runs both |
| L | — | Blank | Starts | Late runs both |
| EL | Starts | Check-in | Passes | Early runs both |

Compare two rules. **Keep** leaves every check-in up. **Clear** removes it if Early passes. Under the plan, every card gives exactly the same events under both rules. Even a log of every posting, removal and test would leave the rule undecided.

In a disposable replay, draw EL and make Early pass. Leave Late's instructions alone.

| Rule | What Late sees | What Late does | Report |
| :--- | :--- | :--- | :--- |
| Keep | Check-in | Passes | Missing |
| Clear | Blank | Starts | Complete |

Clearing the idle check-in rescued this job. Would you use Clear for the next hundred?

## Let the desks decide

Of the four cards that give Early a job, three also give Late one. Under the proposed plan, starting costs Early two units. With Keep, passing would cost six. With Clear, passing costs six only on the E card. **Early can cut its expected cost from 2 to 1½ by passing.**

Under Clear, a surviving check-in proves Early started. Late can safely pass. A blank proves that nobody has started, so Late spends two to avoid losing six. Anticipating those responses, Early always passes. Every E card now goes unanswered.

Under Keep, the plan holds. Even if Late sometimes starts on seeing the check-in, Early still prefers to start. If Late always starts there, Early pays an average of 1¼ to start and 1½ to pass. If Late never starts there, the costs are two and six. The difference varies linearly between those extremes. Knowing Early starts, Late passes on a check-in.

Keep depends on the board posting independently of Early. If Early can hide its check-in simply by passing, the cheaper alternative returns.

## Can the desks still share the work?

Hide the board until both have chosen. Each desk now faces the same calculation Early faced under Keep. Both start whenever active. Every report arrives, and on EL each desk runs one test. With Keep, Early did both.

| Rule | Average cost when Early is active | Average cost when Late is active | Chance of a missing report |
| :--- | ---: | ---: | ---: |
| Keep | 2 | ½ | 0 |
| Clear | 1½ | 2 | 1/5 |
| Show the board later | 1¼ | 1¼ | 0 |

The two ways to finish every job give the desks different reasons to favor a rule. Early would rather share the tests. Late saves effort under Keep.

The behavior persists over a range of costs. Let $b$ be the cost of a missing report and $p$ the chance of being alone given that you have a job, the same for either desk. It suffices that

$$
1+p < pb < 2.
$$

The lower bound makes it worth starting even when the other desk always starts if present. The upper bound makes passing under Clear cheaper than doing both tests.

<details>
<summary>What if the board sometimes keeps an idle check-in?</summary>

Let $r$ be the chance that an idle check-in survives until Late looks. The board draws independently after Early passes. A starter's check-in always survives. Both desks know the rule.

| $r$ | Chance Early starts | Chance Late starts on a check-in | Missing reports overall |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 1/5 |
| 1/12 | 1/4 | 1/3 | 7/40 |
| 1/10 | 2/7 | 1/6 | 5/28 |
| 1/9 | 4/13 to 1 | 0 | 12/65 down to 0 |
| Above 1/9 | 1 | 0 | 0 |

These are mutual best responses. The middle columns describe what each active desk does when it faces that choice. At $r=0$ the check-in never reaches Late in equilibrium. The table specifies how Late would respond if Early did start.

Write $x$ for Early's start probability and $y$ for Late's start probability on a check-in. Late always starts on a blank. Early's costs of starting and passing are

$$
2-\frac{3}{4}y, \qquad \frac{3}{2} + \frac{9}{2} r(1-y).
$$

At $y=1$ starting wins. At $y=0$ it wins precisely when $r>1/9$. Above that threshold Early always starts. At equality Early can mix if Late always passes on a check-in.

Among check-ins that reach Late, the fraction coming from a starter is $s=x/(x+(1-x)r)$ whenever the denominator is positive. Late compares $2-s$ to $6(1-s)$ and passes if $s>4/5$. At $s=4/5$ either choice works. For $r=1/9$ this lets Late always pass on a check-in provided $x\ge 4/13$.

For $0<r<1/9$, neither desk can settle on a single choice in these two decisions. If Early always starts, Late passes on a check-in and Early wants to pass. If Early always passes, Late starts on a check-in and Early wants to start. Setting both cost differences to zero gives

$$
x=\frac{4r}{1+4r},\qquad y=\frac{2-18r}{3-18r}.
$$

Failures come from the E card and from EL with a surviving idle check-in on which Late passes. Their total probability is $(1-x)(1+3r(1-y))/5$. Raising retention from 1/12 to 1/10 makes Early start more often, yet **more reports go missing**. Late passes on a check-in more often too.

</details>

From the profile repository root, run [the offline replay](check_idle.py) with Python 3.9 or later.

```sh
python acts/check_idle.py
python acts/check_idle.py 1/12 1/10 1/9
```

The program compares the event records, replays the forced pass and uses exact fractions to test each desk's predicted choices against all its pure strategies. Nothing is posted or removed outside the simulation.

[Did the withdrawal change the action?](withdrawal.md) · [When does opening an envelope change the work?](envelope.md) · [All notes](README.md)
