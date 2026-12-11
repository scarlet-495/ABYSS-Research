"""Exact checks independent of the historical and Astra implementation."""
from collections import Counter
import itertools
import json
from functools import cache
from math import comb


def cycle_walks(n, length):
    """Closed walks from a specified start, counting signed increments."""
    return sum(comb(length, j) for j in range(length + 1) if (2*j-length) % n == 0)


def diamond_cycles(s):
    edges = []
    for vertex in range(s):
        for intermediate in (s + 2*vertex, s + 2*vertex + 1):
            edges += [(vertex, intermediate), (intermediate, (vertex+1) % s)]
    result = 0
    for selection in itertools.combinations(edges, 2*s):
        counts = Counter(itertools.chain.from_iterable(selection))
        if set(counts.values()) != {2}:
            continue
        adjacent = {v: set() for v in counts}
        for x, y in selection:
            adjacent[x].add(y)
            adjacent[y].add(x)
        seen = {next(iter(counts))}
        while set().union(*(adjacent[v] for v in seen)) - seen:
            seen |= set().union(*(adjacent[v] for v in seen))
        result += seen == set(counts)
    return result


def binary_controls(budget):
    @cache
    def bellman(remaining, world0, world1):
        if remaining == 0:
            return min(world0, world1)
        read_a = bellman(remaining-1, 3*world0, 2*world1) + bellman(remaining-1, world0, 2*world1)
        read_b = bellman(remaining-1, 2*world0, 3*world1) + bellman(remaining-1, 2*world0, world1)
        return min(read_a, read_b)

    fixed = []
    for first in range(budget+1):
        score = 0
        for responses in itertools.product((False, True), repeat=budget):
            a = sum(responses[:first])
            b = sum(responses[first:])
            score += min(3**a * 2**(budget-first), 3**b * 2**first)
        fixed.append(score)
    return [bellman(budget, 1, 1), min(fixed)]


def hypergraph_chains():
    """Replace every incidence in a small, initially illegal tensor diagram."""
    diagram = [(0, 0, 1), (0, 0, 1), (2, 1, 2)]
    unary = [(0,), (2,)]
    results = {}
    for j in range(1, 5):
        fresh = itertools.count(3)
        realised = list(unary)
        for query in diagram:
            ends = []
            for slot, old in enumerate(query):
                left = old
                for _ in range(j):
                    internals = [next(fresh) for _ in range(len(query)-1)]
                    right = next(fresh)
                    for end in (left, right):
                        ordered = internals.copy()
                        ordered.insert(slot, end)
                        realised.append(tuple(ordered))
                    left = right
                ends.append(left)
            realised.append(tuple(ends))
        assert len(set(realised)) == len(realised)
        assert all(len(row) == len(set(row)) for row in realised)
        degrees = Counter(itertools.chain.from_iterable(realised))
        old = Counter(itertools.chain.from_iterable(diagram + unary))
        assert all(degrees[v] == old[v] for v in old)
        assert all(degrees[v] == 2 for v in degrees.keys() - old.keys())
        assert len(realised) == len(diagram + unary) + 2*j*sum(map(len,diagram))
        results[j] = len(realised)
    return results


def main():
    cover = {}
    for m in (6, 8, 10, 12):
        assert all(cycle_walks(m,k) == cycle_walks(2*m,k) for k in range(m))
        gap = 2*m*(cycle_walks(m,m)-cycle_walks(2*m,m))
        assert gap == 4*m
        cover[m] = gap
    diamonds = {s: diamond_cycles(s) for s in (3, 4, 5)}
    assert diamonds == {3: 8, 4: 16, 5: 32}
    b6 = {q: binary_controls(q) for q in (5, 6, 7)}
    assert b6 == {5: [547,552], 6: [2028,2052], 7: [7579,7703]}
    print(json.dumps({"cover_gaps": cover, "diamond_cycles": diamonds, "binary_numerators": b6,
                      "wire_replacement": hypergraph_chains()}, indent=2))


if __name__ == "__main__":
    main()
