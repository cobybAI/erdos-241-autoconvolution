# Erdős Problem #241: Logarithmic remainder and equality restrictions

**Status: Unrefereed AI-generated research preprint, December 13, 2026.**

[Read the paper (PDF)](paper.pdf) · [LaTeX source](erdos_241_revised_paper.tex) · [Referee report](erdos_241_referee_report.md) · [Final revision report](erdos_241_final_revision_report.md)

## Problem and proposed results

Let F₃(N) be the maximum size of a subset of {1, …, N} whose unordered three-term sums, including repetitions, are all distinct. Erdős Problem #241 asks whether F₃(N) = (1 + o(1))N^(1/3).

The manuscript proposes a refinement of the classical autoconvolution upper bound:

$$F_3(N)\le cN^{1/3}+\left(\frac{4\sqrt{2/\beta}}{9\pi\sqrt{3}}+o(1)\right)\log N,$$

where β is the optimal L² autoconvolution energy of a probability density supported on an interval of length one, and c = (2/β)^(1/3) ≈ 1.51546117. The logarithmic coefficient is approximately 0.15238.

The paper also proposes a refined modular-energy inequality, a spectral reduction for hypothetical extremal sequences, two necessary equality restrictions, and two results ruling out specific proof strategies. The leading constant is unchanged. The conjecture remains open.

## Verification and limitations

- `AtomBounds.lean`: five supporting algebraic theorems checked in the Lean 4 web editor with Mathlib, using only `propext`, `Classical.choice`, and `Quot.sound`. See `lean-verification.png`. The analytic inputs are hypotheses, not formally verified conclusions.
- `verify.py`: exact rational and finite combinatorial checks. A fresh local run passed, including enumeration of all 32,767 nonempty subsets of [15], of which 558 are B₃ sets. See `verification-rerun.txt`.
- `explore.py`, `pairs.py`, and associated numerical outputs: exploratory diagnostics, not proofs.
- The main analytic proofs have undergone AI review, not independent human peer review or full formal verification. Correctness and originality remain subject to independent scrutiny. No claim of optimality of the remainder is made.
- Earlier modular-energy bounds by Yi Yu are credited in the manuscript. The AI literature audit reports no precedent for the proposed logarithmic refinement; priority is not independently established.

## Reproduce the finite checks

Run from the repository root with Python 3.9 or newer, without optimization:

```sh
python verify.py
```

No external Python packages are required for this checker. The Lean file imports Mathlib and includes five `#print axioms` commands. The screenshot records the earlier interactive verification; this package does not include a pinned Lean project or a fresh Lean compilation.

## Provenance

Research directed and released by CobybAI. Mathematical discovery and checkpoints: GPT-6.3 Astra. AI auditing, revisions, and manuscript preparation: Gemini. The `checkpoints/` directory preserves earlier research material, which is superseded by the revised paper where they differ. The referee report is AI-generated, not a journal referee decision.

Corrections, counterexamples, references to overlapping work, and independent proof audits are welcome through GitHub Issues.

Problem reference: https://www.erdosproblems.com/241
Prior preprint index: https://aixiv.online/problems/erdos-241

## Build the manuscript

Run `pdflatex erdos_241_revised_paper.tex` twice with a standard TeX Live installation. The supplied source compiled locally to 17 pages.
