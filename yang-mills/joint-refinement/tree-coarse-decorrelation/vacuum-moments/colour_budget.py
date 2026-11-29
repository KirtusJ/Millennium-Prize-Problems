"""Support budgets for the individual components of the 156-link shape gradient."""

from collections import defaultdict
from itertools import combinations
from functools import lru_cache
from haar_words import expansion, profile


def colour(e):
    mu, pos = divmod(e - 1, 1000)
    return 2 * mu + (pos // 100 + pos // 10 % 10 + pos % 10) % 2


@lru_cache(None)
def families():
    by = defaultdict(set)
    for w in expansion():
        p = tuple(sorted(profile(w).items()))
        for e, _ in p:
            by[e].add(p)
    return by


@lru_cache(None)
def profiles(tight, mask=0):
    result = {}

    def selected(e):
        mu, pos = divmod(e - 1, 1000)
        s = (pos // 100, pos // 10 % 10, pos % 10)[mu]
        return colour(e) ^ ((mask >> s) & 1)

    for e, terms in families().items():
        layers = [set() for _ in range(6)]
        degrees = defaultdict(int)
        for p in terms:
            for edge, n in p:
                degrees[edge] = max(degrees[edge], n)
            for c in range(6):
                layers[c].add(tuple((k, n) for k, n in p if selected(k) == c))
        if tight:
            local = []
            for layer in layers:
                maxima = {}
                for term in layer:
                    for s in range(1, len(term) + 1):
                        for subset in combinations(term, s):
                            keys = tuple(k for k, n in subset)
                            ns = tuple(n for k, n in subset)
                            if keys in maxima:
                                ns = tuple(map(max, zip(ns, maxima[keys])))
                            maxima[keys] = ns
                local.append(set(tuple(sorted(ns)) for ns in maxima.values()) or {()})
            result[e] = local
        else:
            result[e] = [
                {tuple(sorted(degrees[k] for k, n in s)) for s in layer} for layer in layers
            ]
    return result


def budgets(cost, tight=False):
    return {
        e: sum(max(sum(cost[k] for k in s) for s in layer) for layer in layers)
        for e, layers in profiles(tight).items()
    }


def optimized(cost):
    # Simultaneously reversing both parity labels does not change their sum.
    # Each field and direction may use its own best admissible partition.
    levels = [
        max(
            ((e - 1) % 1000 // 100, (e - 1) % 100 // 10, (e - 1) % 10)[mu]
            for e in families()
            if (e - 1) // 1000 == mu
        )
        for mu in range(3)
    ]
    candidates = [{} for _ in range(3)]
    for mask in range(0, 2 ** (max(levels) + 1), 2):
        for e, layers in profiles(True, mask).items():
            for mu in range(3):
                if mask >= 2 ** (levels[mu] + 1):
                    continue
                score = sum(
                    max(sum(cost[n] for n in s) for s in layer)
                    for layer in layers[2 * mu : 2 * mu + 2]
                )
                candidates[mu][e] = min(candidates[mu].get(e, (score, mask)), (score, mask))
    return {e: sum(table[e][0] for table in candidates) for e in families()}


if __name__ == "__main__":
    for tight in (False, True):
        cost = [0, 42, 79, 113, 146]
        r = budgets(cost, tight)
        print("tight", tight, cost, min(r.values()), max(r.values()))
