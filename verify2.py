#!/usr/bin/env python3
"""Second, independent implementation: recursive derivation of N(a,b).

Unlike verify.py (iterative closure), this computes each N(a,b) by
memoised recursion over a+b, trying every rule whose inputs have
strictly smaller a+b (base entries and trivial entries are leaves).
c-profiles are recomputed by enumerating all subsets of the 12 points.
"""
import json, itertools
from functools import lru_cache

data = json.load(open('data.json'))
claimed = json.load(open('claimed.json'))
m = data['a44_points']; s = data['a44_colours']
col = {}
idx = 0
for k in range(m):
    for j in range(k):
        for i in range(j):
            col[frozenset((i, j, k))] = int(s[idx]); idx += 1

def mono(S, q):
    return all(col[frozenset(t)] == q for t in itertools.combinations(S, 3))

assert not any(mono(S, 0) or mono(S, 1) for S in itertools.combinations(range(m), 4))

profiles = {}
for key, beats in data['tournaments'].items():
    prof = []
    for i in range(m):
        pair = []
        for q in (0, 1):
            best = 1
            for r in range(2, 5):
                for S in itertools.combinations(range(m), r):
                    if i not in S or not mono(S, q):
                        continue
                    if q == 0 and all(beats[i][j] == '1' for j in S if j != i):
                        best = max(best, r)
                    if q == 1 and all(beats[j][i] == '1' for j in S if j != i):
                        best = max(best, r)
            pair.append(best)
        prof.append(tuple(pair))
    profiles[key] = prof

base = {}
for key, (v, _src) in data['base'].items():
    a, b = map(int, key.split(',')); base[(a, b)] = v

@lru_cache(maxsize=None)
def N(a, b):
    if a > b:
        return N(b, a)
    if a == 2:
        return 1
    if a == 3:
        return b - 1
    best = base.get((a, b), 0)
    # two-block
    best = max(best, N(a - 1, b) + N(a, b - 1))
    # factor 31: N(a,b) >= 31 N(a-2,b-2) for a,b>=6
    if a >= 6 and b >= 6:
        best = max(best, 31 * N(a - 2, b - 2))
    # product: a = x+u-2, b = y+v-2 with x,u,y,v>=3, smaller sums
    for x in range(3, a):
        u = a - x + 2
        if u < 3: continue
        for y in range(3, b + 1):
            v = b - y + 2
            if v < 3: continue
            if x + y < a + b and u + v < a + b:
                best = max(best, N(x, y) * N(u, v))
    # A44 tournament step for exactly this (a,b)
    key = f'{a},{b}'
    if key in profiles:
        tot = sum(N(a - c0 + 1, b - c1 + 1) for c0, c1 in profiles[key])
        best = max(best, tot)
    return best

for key, v in sorted(claimed.items()):
    a, b = map(int, key.split(','))
    got = N(a, b)
    print(f'N({a},{b}) recursive={got} claimed={v}')
    assert got == v, (key, got, v)
print('VERIFY2 ALL CHECKS PASS')
