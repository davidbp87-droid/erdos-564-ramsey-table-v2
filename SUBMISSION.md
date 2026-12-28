# Submission — Erdős problem #564 (finite partial result)

I submit a finite partial result for Erdős problem #564 ($500): lower
bounds for the 3-uniform Ramsey numbers R(a,b;3), 4 ≤ a ≤ b ≤ 12, in
particular

- R(6,9;3) ≥ 3363, R(6,10;3) ≥ 5512, R(7,9;3) ≥ 11364,
  R(7,10;3) ≥ 20143, R(8,9;3) ≥ 36883;
- diagonal R₃(9) ≥ 124931, R₃(10) ≥ 625240, R₃(11) ≥ 3872831,
  R₃(12) ≥ 19382410 (iterations of the factor-31 rule, EPAD chqjtf).

This does not settle #564, proves nothing about the growth rate, and
is not prize-eligible.

Method: the block lemma of backlands420 (EPAD awemsx, not claimed as
new there or here) with eight new tournaments on their 12-point
(4,4)-free colouring A44 as outer colourings, combined in a closure
table with cited base colourings (Lysenstøen arXiv:2611.25143;
Hashimoto Zenodo 10.5281/zenodo.24624899; Victorlavado 2026-12-23;
backlands420 EPAD awemsx) and the factor-31 template rule (EPAD
chqjtf, VERIFIED 2026-12-27). The five asymmetric bounds above beat
the closure of those previously located inputs under the same rules;
the diagonal n≥9 values are recorded as iterations, with Rowley's
printed R₃(9) ≥ 15041 the largest previously located printed value.

Repository: (link added at publication). `./run.sh` runs two
independent verifiers (iterative closure and recursive derivation,
both brute-force on A44 and on every tournament c-profile) plus
negative controls. Standard library only.

Novelty was checked 2026-12-28 before computing and before
publishing (EPAD #564 submissions, OEIS value searches, Zenodo/
DataCite, teorth issues, web); no larger bound for the headline pairs
was located. That is a negative search, not a proof of priority.

Disclosure: search, programs and text were produced by Muse (Meta)
Spark 1.3, an AI system, under my direction. I authorised this
submission and did not personally check the computation. No human
peer review.

Signed: David Balsa <davidbp87@gmail.com>. Consent: yes.
