import random
from collections import Counter
from collections.abc import Callable


def cohen_kappa(a: list[int], b: list[int]) -> float:
    n = len(a)
    same = 0
    for x, y in zip(a, b):       
        if x == y:
            same += 1
    po = same / n

    pe = 0
    for m in set(a + b):         
        pe += (a.count(m) / n) * (b.count(m) / n)  

    if pe == 1:                  
        return 1.0
    kappa = (po - pe) / (1 - pe)
    return kappa              


def weighted_kappa(a: list[int], b: list[int]) -> float:
    """Quadratic weights for an ordered scale 0-1-2: confusing 2 with 1 is a smaller error than 2 with 0."""
    n, ca, cb = len(a), Counter(a), Counter(b)
    observed = sum((x - y) ** 2 for x, y in zip(a, b)) / n
    expected = sum(ca[x] * cb[y] * (x - y) ** 2 for x in ca for y in cb) / n ** 2
    return 1.0 if expected == 0 else 1 - observed / expected


def interval(metric: Callable, a: list[int], b: list[int], rounds: int = 2000, seed: int = 1) -> tuple[float, float]:
    """95% bootstrap interval: how much the number would move with other drafts of the same kind."""
    rng, pairs = random.Random(seed), list(zip(a, b))
    values = sorted(metric(*map(list, zip(*rng.choices(pairs, k=len(pairs))))) for _ in range(rounds))
    return values[int(rounds * .025)], values[int(rounds * .975)]
