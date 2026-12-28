# Erdős problem #564 — finite lower bounds R(a,b;3), a,b ≤ 12

**Finite partial result only.** Problem #564 ($500) asks whether
R₃(n) ≥ 2^(2^(cn)) for some c > 0, where R₃(n) is the least m such that
every 2-colouring of the triples of an m-point set has n points all of
whose triples have the same colour. This package does **not** settle
that, proves nothing asymptotic, and is not prize-eligible. (A Dec-2026
Hexagon claim, 2612.02598, purports to answer #564 negatively; it is
not refereed and is not used here.)

Write N(a,b) for the largest number of points of a colouring of triples
with no a points all of whose triples have colour 0 and no b points all
of whose triples have colour 1; R(a,b;3) = N(a,b) + 1, R₃(n) = R(n,n;3).

## Headline values

| bound | points | previous located value |
|---|---:|---|
| R(6,9;3) ≥ 3363 | 3362 | 3318 by 31·N(4,7) closure |
| R(6,10;3) ≥ 5512 | 5511 | 5054 by 31·N(4,8) closure |
| R(7,9;3) ≥ 11364 | 11363 | 10572 by 31·N(5,7) closure |
| R(7,10;3) ≥ 20143 | 20142 | 16586 by 31·N(5,8) closure |
| R(8,9;3) ≥ 36883 | 36882 | 35558 by 31·N(6,7) closure |
| R(9,9;3) ≥ 124931 | 124930 | 15041 printed (Rowley); 4031 at n=7 (EPAD chqjtf) |
| R(10,10;3) ≥ 625240 | 625239 | — |

Full table N(a,b), 4 ≤ a ≤ b ≤ 12, is in `claimed.json` and printed by
`verify.py`. Diagonal: R₃(4..12) ≥ 13, 131, 475, 4031, 20170, 124931,
625240, 3872831, 19382410.

## What is new here, and what is not

New: eight tournaments on the 12-point (4,4)-free colouring A44
(`data.json`, found by the simulated-annealing search in `search/`),
used as outer colourings in the block lemma below for targets
(6,9), (6,10), (7,9), (7,10), (8,9), (7,12), (8,12), (9,12); and the
closure table combining them with the cited inputs. The five headline
asymmetric values above beat the closure of the previously located
inputs under the same rules (right column).

Not new / not claimed: the block lemma (backlands420, EPAD awemsx;
they do not claim it as new either), the factor-31 template rule
(EPAD chqjtf, VERIFIED 2026-12-27), and every base colouring in
`data.json` (Lysenstøen arXiv:2611.25143; Hashimoto Zenodo
10.5281/zenodo.24624899; Victorlavado 2026-12-23; backlands420
github.com/backlands420/erdos-564-explicit-colourings, EPAD awemsx).
Diagonal values at n ≥ 9 are iterations of the factor-31 rule applied
to the n=7,8 values; they are recorded because no printed value above
Rowley's R₃(9) ≥ 15041 was located, not as a new method.

Novelty check 2026-12-28, before computing and again before
publishing: EPAD submissions on #564 (awemsx, chqjtf only located),
OEIS value searches (4030,20169 / 36882 / 124930: no Ramsey sequence),
Zenodo/DataCite queries for Erdős 564 / hypergraph Ramsey, teorth
issues (only #138 status change located), web search for
R(8,9;3)/R(6,9;3)/36882. No larger bound for the headline pairs was
located. A negative search is not a proof of priority.

## Block lemma (backlands420, restated)

Take an (A,B)-free colouring of the triples of m outer points and a
tournament on them. For outer point i let c₀(i) be the largest size of
a set S containing i, all triples of S of colour 0, with i→j for every
other j in S; c₁(i) the same with colour 1 and j→i. Replace i by a
block carrying an (A−c₀(i)+1, B−c₁(i)+1)-free colouring. Colour a
triple in three blocks as the outer triple, inside one block as in that
block, and two points in block i plus one in block j by 0 if i→j, else
1. The result is (A,B)-free: in a monochromatic set S, two blocks
cannot both contain ≥2 points (the two mixed triples would differ), so
either S meets each block once (an outer monochromatic set, size < A
resp. B), or one block contains t ≥ 2 points and the other blocks met,
with i, form a directed monochromatic set, giving t ≤ A−c₀(i) and
|S| ≤ A−1 (colour 0; colour 1 symmetric).

Special cases used: two blocks, N(a,b) ≥ N(a−1,b) + N(a,b−1); product,
N(a+c−2,b+d−2) ≥ N(a,b)·N(c,d); factor 31,
N(a+2,b+2) ≥ 31·N(a,b) for a,b ≥ 4 (EPAD chqjtf template: 31 blocks,
c₀,c₁ ≤ 3, template itself (6,6)-free, so the outer-colouring
condition in the lemma is met for targets A,B ≥ 6).

For the A44 tournaments, c₀(i),c₁(i) ∈ {1,2,3} (A44 is (4,4)-free);
block parameters (A−c₀+1, B−c₁+1) have strictly smaller a+b than
(A,B), so the closure in `verify.py`/`verify2.py` is well-founded.

## Check

    ./run.sh            # verify.py, verify.py --selftest, verify2.py

Standard library only. `verify.py` checks A44 exhaustively, recomputes
every c-profile by brute force, iterates the closure, and compares
with `claimed.json`; `--selftest` runs negative controls (flipped
colour, reversed tournament arrow, inflated claim).
`verify2.py` is a second implementation: memoised recursion over a+b
instead of iterative closure, c-profiles from all subsets.

The large colourings are not expanded; they follow from the lemma and
the cited base colourings, exactly as in backlands420/EPAD awemsx.

## Provenance and disclosure

Search, programs and text were produced by Muse (Meta) Spark 1.3, an AI
system, under the direction of David Balsa <davidbp87@gmail.com>, who
authorised this submission and did not personally check the
computation. No human peer review. Signed: David Balsa
<davidbp87@gmail.com>, consent yes.
