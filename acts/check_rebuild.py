"""Check 'The test passes. Should we rebuild the old catalogue?' offline.

Run with Python 3.9 or later. No files or network access are needed.
"""
from fractions import Fraction as F
from itertools import product
from typing import NamedTuple


WORK = 2
LOSS = 5
THRESHOLD = F(WORK, LOSS)
# (old fault, reset), each pair equally likely
CASES = tuple(product((False, True), repeat=2))


def require(condition):
    if not condition:
        raise AssertionError("The example and the calculation disagree")


def mean(values):
    values = list(values)
    return F(sum(values), len(values))


def observe(case, with_note):
    fault, reset = case
    passed = reset or not fault
    return (passed, reset) if with_note else (passed,)


def decisions(with_note):
    """Enumerate all deterministic rules based only on available observations."""
    observations = [observe(case, with_note) for case in CASES]
    keys = sorted(set(observations))
    costs, scores = [], []
    for bits in product((False, True), repeat=len(keys)):
        rule = dict(zip(keys, bits))
        actions = tuple(rule[key] for key in observations)
        costs.append((mean(WORK if act else LOSS * fault
                           for act, (fault, _) in zip(actions, CASES)), actions))
        scores.append(mean(guess == fault
                           for guess, (fault, _) in zip(actions, CASES)))
    best, choices = min(costs)
    require(sum(cost == best for cost, _ in costs) == 1)
    return best, choices, max(scores)


class Rule(NamedTuple):
    p: F       # probability a completed rebuild leaves a receipt
    good: F    # good delivery without receipt
    faulty: F  # faulty delivery
    logged: F  # good delivery with receipt

    def pay(self, rebuild, fault, receipt):
        if receipt:
            return self.logged
        return self.faulty if fault and not rebuild else self.good

    def outcomes(self, rebuild, fault):
        """Expected (cost to owner, net gain to helper) in this history."""
        owner = helper = F(0)
        for receipt, weight in [(True, self.p), (False, 1 - self.p)]:
            credit = self.pay(rebuild, fault, receipt and rebuild)
            owner += weight * (credit + LOSS * (fault and not rebuild))
            helper += weight * (credit - WORK * rebuild)
        return owner, helper

    def advantage(self, risk):
        """Helper's expected gain from rebuilding instead of keeping."""
        return sum(weight * (self.outcomes(True, fault)[1]
                             - self.outcomes(False, fault)[1])
                   for fault, weight in [(False, 1 - risk), (True, risk)])

    def evaluate(self, optimal):
        require(0 <= self.p <= 1)
        require(all(0 <= credit <= LOSS for credit in self[1:]))
        results = []
        for index, case in enumerate(CASES):
            matches = [f for f, r in CASES
                       if observe((f, r), True) == observe(case, True)]
            gain = self.advantage(mean(matches))
            require(gain != 0 and (gain > 0) == optimal[index])
            results.append(self.outcomes(gain > 0, case[0]))
        return tuple(mean(column) for column in zip(*results))


def main():
    alone, _, score = decisions(False)
    informed, optimal, score_with_note = decisions(True)
    require((alone, informed) == (F(7, 4), F(3, 2)))
    require(score == score_with_note == F(3, 4))
    print("Best guess accuracy with and without note:", score)
    print("Cost without note, with note:", alone, informed)

    for p in (F(2, 5), F(1, 2), F(3, 4), F(1)):
        rule = Rule(p, F("0.20"), F(0), F("0.20") + F("1.92") / p)
        # The advantage is affine in risk, so these checks fix its crossing.
        require(rule.advantage(0) < 0 < rule.advantage(1))
        require(rule.advantage(THRESHOLD) == 0)
        owner, helper = rule.evaluate(optimal)
        require((owner, helper) == (F("1.64"), F("0.14")))
        require(owner - helper == informed)
        print(f"Receipt rate {p}, credit {rule.logged}, "
              f"owner cost {owner}, helper gain {helper}")

    # Below the boundary, the upper bound on the indifference equation
    # is affine in the good-copy credit. Check both ends at a sample rate.
    p = F("0.395")
    require(p * LOSS < WORK == THRESHOLD * LOSS)
    full_credit = Rule(p, F(5), F(0), F(5))
    require(full_credit.advantage(THRESHOLD) == 0)
    require(full_credit.evaluate(optimal)[0] == LOSS)

    # A rule can work for all rows of the table but fail at another risk.
    local = Rule(p, F("0.30"), F(0), F(5))
    owner, helper = local.evaluate(optimal)
    require(owner < alone and helper > 0)
    risk = F("0.45")
    require((1 - risk) * local.good + risk * local.faulty == F("0.165"))
    require(local.outcomes(True, False)[1] == F("0.1565"))
    require(local.advantage(risk) < 0 and risk * LOSS > WORK)
    print(f"Receipt rate {p}, table only: owner cost {owner}, "
          f"helper gain {helper}")
    print(f"At risk {risk}, the helper keeps but rebuilding costs less.")


if __name__ == "__main__":
    main()
