#!/usr/bin/env python3
"""Verify Erdős #564 finite lower-bound table.

Checks, from data.json only:
 1. A44 colouring is (4,4)-free (exhaustive).
 2. Each supplied tournament is a tournament; c0(i), c1(i) recomputed by
    brute force over all subsets containing i.
 3. Closure of the base table under: two-block step, product step,
    factor-31 step (a,b>=4), and the A44 tournament block steps
    (recomputed from the current table; block parameters have smaller
    a+b, so iteration is acyclic in effect).
 4. Claimed table in README/claimed.json equals the closure.
Negative controls are in --selftest.
"""
import json, itertools, sys, copy

def load():
    return json.load(open('data.json')), json.load(open('claimed.json'))

def a44_colours(data):
    m = data['a44_points']; s = data['a44_colours']; col = {}; idx = 0
    for k in range(m):
        for j in range(k):
            for i in range(j):
                col[(i, j, k)] = int(s[idx]); idx += 1
    assert idx == len(s) == m*(m-1)*(m-2)//6
    return m, col

def C3(col, a, b, c):
    return col[tuple(sorted((a, b, c)))]

def check_a44(data):
    m, col = a44_colours(data)
    for S in itertools.combinations(range(m), 4):
        cols = {C3(col, *t) for t in itertools.combinations(S, 3)}
        assert len(cols) == 2, f'monochromatic 4-set {S}'
    return m, col

def c_profile(m, col, beats):
    # beats: list of strings, beats[i][j]='1' iff i->j
    assert len(beats) == m and all(len(r) == m for r in beats)
    for i in range(m):
        assert beats[i][i] == '0'
        for j in range(m):
            if i != j:
                assert beats[i][j] in '01' and beats[i][j] != beats[j][i], (i, j)
    prof = []
    for i in range(m):
        cs = []
        for q in (0, 1):
            best = 1
            others = [j for j in range(m) if j != i]
            for r in range(1, 4):  # c<=3 since A44 is (4,4)-free; check r=3 too
                for S in itertools.combinations(others, r):
                    if q == 0 and not all(beats[i][j] == '1' for j in S):
                        continue
                    if q == 1 and not all(beats[j][i] == '1' for j in S):
                        continue
                    full = (i,) + S
                    if all(C3(col, *t) == q for t in itertools.combinations(full, 3)):
                        best = max(best, r + 1)
            cs.append(best)
        prof.append(tuple(cs))
    return prof

def closure(data, profiles):
    N = {}
    def setv(a, b, v):
        if a > b: a, b = b, a
        if v > N.get((a, b), 0):
            N[(a, b)] = v; return True
        return False
    for a in range(2, 13):
        setv(2, a, 1); setv(3, a, a - 1)
    for key, (v, _src) in data['base'].items():
        a, b = map(int, key.split(',')); setv(a, b, v)
    def size(a, b):
        if a < 2 or b < 2: return 0
        return N.get((min(a, b), max(a, b)), 0)
    for _ in range(60):
        changed = False
        items = list(N.items())
        for (a, b), v in items:
            if a >= 4 and b >= 4 and a + 2 <= 12 and b + 2 <= 12:
                changed |= setv(a + 2, b + 2, 31 * v)
        for a in range(3, 13):
            for b in range(3, 13):
                if (a - 1, b) in N and (a, b - 1) in N:
                    changed |= setv(a, b, N[(a - 1, b)] + N[(a, b - 1)])
        for (a, b), v in items:
            for (c, d), w in items:
                if a + c - 2 <= 12 and b + d - 2 <= 12:
                    changed |= setv(a + c - 2, b + d - 2, v * w)
                if a + d - 2 <= 12 and b + c - 2 <= 12:
                    changed |= setv(a + d - 2, b + c - 2, v * w)
        for key, prof in profiles.items():
            A, B = map(int, key.split(','))
            tot = sum(size(A - c0 + 1, B - c1 + 1) for c0, c1 in prof)
            changed |= setv(A, B, tot)
        if not changed:
            break
    return N

def main():
    data, claimed = load()
    m, col = check_a44(data)
    profiles = {k: c_profile(m, col, v) for k, v in data['tournaments'].items()}
    for k in sorted(profiles):
        print('tournament', k, 'c-profile', profiles[k])
    N = closure(data, profiles)
    ok = True
    for key, v in claimed.items():
        a, b = map(int, key.split(','))
        got = N.get((min(a, b), max(a, b)), 0)
        status = 'OK' if got == v else f'MISMATCH closure={got}'
        if got != v: ok = False
        print(f'N({a},{b}) >= {v}  [{status}]  R({a},{b};3) >= {v+1}')
    assert ok
    print('ALL CHECKS PASS')

def selftest():
    data, claimed = load()
    m, col = check_a44(data)
    # negative control 1: flip one A44 colour -> must create mono 4-set or change profile
    bad = copy.deepcopy(data)
    s = list(bad['a44_colours']); s[0] = '1' if s[0] == '0' else '0'
    bad['a44_colours'] = ''.join(s)
    try:
        check_a44(bad); print('control1: colour flip not detected (may still be (4,4)-free)')
    except AssertionError:
        print('control1 PASS: flipped colour creates monochromatic 4-set')
    # negative control 2: reverse one tournament arrow -> profile/closure must change or fail
    bad2 = copy.deepcopy(data)
    k = sorted(bad2['tournaments'])[0]
    rows = [list(r) for r in bad2['tournaments'][k]]
    rows[0][1], rows[1][0] = rows[1][0], rows[0][1]
    bad2['tournaments'][k] = [''.join(r) for r in rows]
    prof = {kk: c_profile(m, col, v) for kk, v in bad2['tournaments'].items()}
    N = closure(bad2, prof)
    a, b = map(int, k.split(','))
    print(f'control2: reversed arrow in {k}: closure N={N[(a,b)]} claimed={claimed[k]} '
          f'({"detected" if N[(a,b)] != claimed[k] else "same value, not a failure of the claim"})')
    # negative control 3: tampered claim must mismatch
    prof0 = {kk: c_profile(m, col, v) for kk, v in data['tournaments'].items()}
    N0 = closure(data, prof0)
    assert N0[(8, 9)] != claimed['8,9'] + 1
    print('control3 PASS: inflated claim would mismatch closure')
    print('SELFTEST DONE')

if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest()
    else:
        main()
