"""Finite exact examples for MFDE. Run with Python 3.11+ (standard library)."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def require(value, message):
    if not value:
        raise ValueError(message)


def shared_pair():
    z = F(1, 8)
    signs = (-1, 1)
    laws = []
    for latent_product in [(0,), signs]:
        table = {}
        for a, b in product(signs, repeat=2):
            table[a, b] = sum((1 + a*z*x)*(1 + b*z*x)
                              for x in latent_product) / (4*len(latent_product))
        require(sum(table.values()) == 1, "path normalization")
        laws.append(table)
    require(all(sum(p[a, b]*a for a, b in p) == 0 for p in laws), "first moment")
    means = [sum(p[a, b]*a*b for a, b in p) for p in laws]
    require(means == [0, z*z], "second moment")
    return {"product_gap": str(means[1]-means[0]), "signal": str(z)}


def finite_type():
    """Full scalar pair model. Path and cycle envelopes on a rational grid."""
    laws = [(F(i, 4), F(j, 4)) for i in range(5) for j in range(5-i)]
    moments = [((u-v)**2, u+v) for u, v in laws]  # masses at +1 and -1
    checks = 0
    for (a, v), (b, w) in product(moments, repeat=2):
        base = max(abs(a-b), abs(a*v-b*w), abs(v*v-w*w), abs(v**3-w**3))
        for k in range(2, 17):
            require(abs(a*v**(k-1)-b*w**(k-1)) <= k*base, "path bound")
            require(abs(v**k-w**k) <= k*base, "cycle bound")
            checks += 2
    return checks


def diamond_block():
    """Exact Walsh and likelihood comparison for the fixed-dimension chain, s=2."""
    edges = []
    for a in range(2):
        for mid in (3+2*a, 4+2*a):
            edges.extend(((a, mid), (mid, a+1)))
    edges.append((2, 0))
    h, n = len(edges), 7
    z = F(1, 16)
    # Density numerator over 16^h. A sign pattern is encoded by its minus bits.
    # Compute by averaging the actual conditional channel over all latent signs.
    masks = list(range(1 << h))
    weights = {(h-j): 17**j * 15**(h-j) for j in range(h+1)}
    def numerators(b):
        latent_masks = []
        for x in product((-1, 1), repeat=n):
            latent_masks.append(sum(1 << j for j, (u,v) in enumerate(edges)
                                    if b*x[u]*x[v] < 0))
        return [sum(weights[(a ^ t).bit_count()] for t in latent_masks) for a in masks]
    pos, neg = numerators(1), numerators(-1)
    den = 2**n * 16**h
    gap = [F(a-b, den) for a,b in zip(pos,neg)]
    direct = sum(g*g for g in gap)/(1 << h)
    differences = []
    for mask in masks:
        used = [0] * n
        for j,(u,v) in enumerate(edges):
            if mask >> j & 1:
                used[u] += 1
                used[v] += 1
        k = mask.bit_count()
        if k % 2 and all(t % 2 == 0 for t in used):
            differences.append(2*z**k)
    require(direct == sum(d*d for d in differences), "Parseval or channel mismatch")
    require(differences.count(2*z**5) == 4, "shortest odd cycles")
    return {"edges":h, "sign_patterns":2**h, "m":5, "shortest_masks":4,
            "exact_energy":str(direct)}


def cover_gap():
    """Trace of adjacency powers by integer walk propagation, without a lift formula."""
    def trace(size, steps):
        state = [1]+[0]*(size-1)
        for _ in range(steps):
            state = [state[(i-1)%size]+state[(i+1)%size] for i in range(size)]
        return size*state[0]
    result = {}
    for m in (6,8,10,12):
        differences = [2*trace(m,k)-trace(2*m,k) for k in range(1,m+1)]
        require(differences == [0]*(m-1)+[4*m], "cover traces")
        result[str(m)] = differences[-1]
    return result


def run():
    return {"shared_pair":shared_pair(), "finite_type_inequalities":finite_type(),
            "diamond":diamond_block(), "cover_trace_gaps":cover_gap()}


if __name__ == "__main__":
    result = run()
    expected = Path(__file__).resolve().parents[1] / "verification/release_expected.json"
    require(result == json.loads(expected.read_text()), "release fixture differs")
    print(json.dumps(result, indent=2))
