# Referee Report: Erdős Problem #241 — Logarithmic Remainder Bound and Two Necessary Equality Restrictions

**Date:** December 13, 2026  
**Role:** Independent Mathematical Referee  
**Recommendation:** **Major Revision / Conditional Acceptance** (as a rigorous secondary-term and structural paper in additive combinatorics, subject to the repairs incorporated in the revised manuscript and explicit verification of online preprint priority).

---

## 1. Executive Summary and Overall Verdict

The submitted work investigates the extremal $L^2$ autoconvolution bound for $B_3$ sets $A \subset \{1,\ldots,N\}$ (Erdős Problem #241), where $F_3(N) \le (c+o(1))N^{1/3}$ with $c=(2/\beta)^{1/3}$ and $\beta = \inf_{\|f\|_1=1, f\ge 0, \operatorname{supp}(f)\subset [-1/2,1/2]} \|\widehat{f}\|_4^4$. The paper does **not** improve the leading constant $c$ and does **not** resolve Erdős Problem #241; rather, it contributes:

1. **A quantitative modular pair-sum energy bound and logarithmic remainder theorem (Theorem 1.1 / former Theorem A):** For any $B_3$ set $A \subset \{1,\ldots,N\}$ of size $n$ and modulus $q$ with $s=\sqrt{qn/N}\to 0$, $\frac{\beta q E_q}{2nN} \le 1 + (\frac{4}{\pi\sqrt{3}}+o(1))s\log(1/s)$, yielding at $q=1$ the unconditional bound $F_3(N) \le c N^{1/3} + (\frac{4\sqrt{2/\beta}}{9\pi\sqrt{3}} + o(1))\log N$ together with interior coverage ($h_A(k)=2$ for all but $o(N)$ integers in $\{1,\ldots,N\}\setminus A$) under saturation.
2. **A complete reduction to a stationary limiting equality process** (Theorems 1.2 / former Theorems B and C) with $|X|\le 2$ and truncated third-order moment law.
3. **Two necessary restrictions on any equality process:** inner-edge concentration and divergence of all moments strictly above $2$ at width $d\downarrow 0$ (Theorem 1.3), together with its arithmetic translation to exterior holes $O_{N,d}$ (Corollary 1.4); and a mandatory spectral atom at $2$ with mass $p \in (0.0966, 0.324)$ for compressed multiplication operators $T_\lambda = L_\lambda M_{|X|^2} L_\lambda$ (Theorem 1.5).
4. **Two rigorous negative/obstruction results:** a certified four-mode counterexample to a naive spectral shortcut (Proposition 6.1) and an exact finite-site polynomial realizability theorem at large spacings (Proposition 6.2).

**Verdict on Correctness:** After a line-by-line audit of every inequality, constant, and limiting step, **no fatal mathematical error** was found. Several minor gaps, compressed justifications, and presentation weaknesses were identified and repaired in the accompanying revised manuscript (`erdos_241_revised_paper.tex`).

**Verdict on Originality:** Subject to the search limitations noted in Section 3, the leading constant $c=(2/\beta)^{1/3}$ is classical (Green 2001; numerical enclosures by White 2024 and Rechnitzer 2026) and is properly attributed. The explicit $O(\log N)$ secondary remainder term with constant $\frac{4\sqrt{2/\beta}}{9\pi\sqrt{3}}$, the modular-energy bound, the inner-edge moment divergence, the exterior-hole Fourier $L^1$ restriction, and the mandatory spectral atom at $2$ were **not** found in the indexed peer-reviewed literature.

**Verdict on Significance:** Moderate-to-high for specialists in additive combinatorics and harmonic analysis. Although the paper does not break the autoconvolution barrier $c$, an explicit $O(\log N)$ secondary bound for $F_3(N)$ and a clear structural map of why the equality regime resists both elementary spectral shortcuts and finite-site polynomial positivity tests are publishable in a solid specialized journal (e.g., *Acta Arithmetica*, *Combinatorica*, *Canadian Mathematical Bulletin*, or *Experimental Mathematics* / *Journal of Number Theory*), provided all claims remain strictly scoped and formal-verification boundaries are stated transparently.

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Priority Audit: The Logarithmic Remainder Theorem (Theorem 1.1 / Former Theorem A)

Every step of the logarithmic remainder theorem was independently re-derived and numerically cross-checked:

- **Combinatorial bound $R_A(t) \le 2n + (2n-3)r_A(t) \le 2n + 2nr_A(t)$:** Verified for both $t \ne 0$ and $t = 0$ (where $R_A(0) = n(2n-1) = 2n + (2n-3)n$).
- **Modular autoconvolution lower bound $\sum_j \int |\widehat{F}_j|^4 \ge \beta q E_q / M$:** Verified via finite Parseval on $\mathbb{Z}/q\mathbb{Z}$ and Hölder with exponents $(4/3, 4)$ on the nonnegative mixture $g = E_q^{-1}\sum_r b_r f_r$. Support length is $M = N + H - 1 < N + H$, so $B := \beta q E_q / (N+H) \le I$ is valid.
- **Poisson summation remainder:** $q\sum_{q\mid t} W_H(t) = 1 + O((q/H)^2) = 1 + O(s^2/n^2)$ since $q/H = s/n \to 0$. Multiplying by $2n$ gives $O(s^2/n)$, which is strictly tighter than the checkpoint's $O(ns^2)$.
- **Two smoothing perturbations:**
  - Uniform smoothing of length $N/T$ ($T \ge 1$) enlarges support to $\le (N+H)(1+1/T)$, costing at most $D + B/T$ with loss multiplier $\ge 1 - \pi^{-4}$ for $N|\xi| > T$. Verified.
  - Two-translate averaging at shift $vN$ enlarges support to $\le (N+H)(1+v)$, costing at most $D + vB$ with loss multiplier $1 - \cos^4(\pi vN\xi)$. Verified.
- **Dirichlet integral constant $C = 3\pi^2/4$:** Verified analytically via $1-\cos^4(\pi y) = \frac{1}{2}(1-\cos(2\pi y)) + \frac{1}{8}(1-\cos(4\pi y))$ and numerically ($C_{200} \approx 7.3004 \to 3\pi^2/4 \approx 7.402203$).
- **Three-region decomposition of $J$ ($N|\xi|<L$, $L\le N|\xi|\le 1/(sL^2)$, $N|\xi|>1/(sL^2)$ with $L = \sqrt{\ell}$):**
  - Core: $J_{\mathrm{core}} = O(s\sqrt{L}) = o(s\ell)$. Verified.
  - Tail: Applying uniform smoothing at $T = 1/(sL^2)$ and $\sum_j \int w = qW(0)/H = O(s/n)$ gives $J_{\mathrm{tail}} = O(\sqrt{sd} + sL) = O(\sqrt{sd}) + o(s\ell)$. Verified.
  - Mid-range: Cauchy--Schwarz gives $J_{\mathrm{mid}}^2 \le \frac{2q\ell}{NC_L}(D/(sL) + B\ell) = \frac{2}{C_L}(s\ell d/L + (B/n)s^2\ell^2)$. Since $B/n \le 2 + O(\sqrt{s})$, this gives $(2/\sqrt{C} + o(1))s\ell + O(\sqrt{s\ell d/L})$. Verified.
- **Defect absorption and cube root:** AM--GM absorbs $O(\sqrt{sd} + \sqrt{s\ell d/L})$ into $-d/4$ at cost $O(s + s\ell/L) = o(s\ell)$. Since $2/\sqrt{C} = 4/(\pi\sqrt{3})$, multiplying by $1+s$ yields $\frac{\beta q E_q}{2nN} + \frac{d}{4} \le 1 + (\frac{4}{\pi\sqrt{3}} + o(1))s\ell$. At $q=1$, handling $n < cN^{1/3}$ trivially and using $(1+x)^{1/3} \le 1 + x/3$ for $n \ge cN^{1/3}$ (where $s = (1+o(1))\sqrt{c}N^{-1/3}$ and $\ell = (1+o(1))\frac{1}{3}\log N$) yields the exact coefficient $\frac{4\sqrt{2/\beta}}{9\pi\sqrt{3}} \approx 0.152379$.
- **Interior coverage under $n^3/N \to 2/\beta$:** Mixing the rescaled density $g$ with $u=\mathbf{1}_{[0,1]}$ in proportion $\sqrt{\eta}$ yields $\int_0^1 (g*g*\tilde{g}) \ge \beta - O(\sqrt{\eta})$, and undoing the rescaling bounds the number of $k \in \{1,\ldots,N\}\setminus A$ with $h_A(k) < 2$ by $O(N\sqrt{\eta} + n^2) = o(N)$. Verified.

**Repairs applied to Theorem 1.1:** (i) Promoted from prose audit to a formal theorem statement; (ii) added explicit hypothesis $q = o(N/n)$; (iii) explicitly treated the trivial case $n < cN^{1/3}$ so the $q=1$ bound holds unconditionally for $F_3(N)$; (iv) used the exact concavity bound $(1+x)^{1/3} \le 1+x/3$.

### 2.2 Audit of Theorems 1.2–1.5, Corollary 1.4, and Propositions 6.1–6.2

- **Theorem 1.2(i) (Distributional cutoff / former Theorem B):** Sound, except the submitted draft applied $\int a\Lambda d$ directly to the discontinuous indicator $g = \mathbf{1}_{u>t}$ arising from the cornered function $f(u)=(1-t^2/u^2)_+$. **Repaired** in the revised paper by regularizing $f$ to a smooth nondecreasing $f_\delta \in C^\infty([0,\infty))$: the key identity $2g_\delta - b_\delta = 2f_\delta$ remains smooth and nondecreasing for every $\delta > 0$, allowing clean passage $\delta \downarrow 0$ at fixed $N$.
- **Theorem 1.2(ii) (Off-major-arc sixth moment / former Theorem C) and Passage to the Process:** Verified. The Hilbert-transform cubic identity $\int u(|P_+ u|^2 + |P_- u|^2) = \frac{2}{3}m - a\int u^2 + a^3/3 \le \frac{2}{3}m$ is exact.
- **Theorem 1.3 (Inner-edge concentration):** Verified across all four steps (two-sided endpoint estimates $\mu([1/2-d,1/2])\asymp\sqrt{d}$, $\beta-h(d)\asymp d$, exterior band power $\asymp d^{3/2}$; upper half-plane identity $2\pi i J = CB' + DA' - J'/2 + (PU)'$; whitening and fourth-moment variance bound excluding $B_\infty \equiv 0$; moment divergence and weighted bound $\mathbb{E}|C_d(i)B_d(i)|^2 \ll d\log(2/d)$).
- **Corollary 1.4 (Exterior holes):** Verified. **Repaired** minor omission of the explicit factor $\frac{1}{2}$ from $\mathbf{1}_{O_{N,d}} = 1 - \frac{1}{2}h_A$ and the $O(1)$ conversion between $n^{3/2}$ and $\sqrt{|O_{N,d}|}$.
- **Theorem 1.5 (Mandatory spectral atom at $2$):** Verified. **Repaired** minor gap in $K_\lambda = L_\lambda K_\lambda L_\lambda$ by explicitly excluding shift eigenfrequencies at $\pm 1/2 - \lambda$ as well as $-\lambda$ (still a countable null set $\Lambda_{\mathrm{exc}}$). Independently executed `verify.py`, confirming the exact 1024-cell rational step energy ($\approx 0.5748724 < 23/40$) and rational atom enclosure $(20/207, 27991409/86453218) \subset (0.0966, 0.324)$.
- **Proposition 6.1 (Four-mode counterexample):** Verified algebraically and via `verify.py`. **Repaired** wording ambiguity where the draft stated $P'(t) > 0$ "there and throughout" (strictly holds on $(-\infty, -1-\sqrt{2}) \supset (-3.61,-3.60)$, not on all of $\mathbb{R}$).
- **Proposition 6.2 (Finite-site realizability at large spacings):** Verified.
- **Removed / segregated unsupported items:** Removed the dangling reference to an unstated "equation (10)" from an earlier checkpoint, and segregated non-rigorous numerical explorations (`pairs.py`, `explore.py`, `numerics.txt`) into Section 6.3 so they are cleanly separated from proven theorems.

---

## 3. Literature and Originality Assessment

A literature search was conducted across arXiv, Cambridge Core, ResearchGate, and combinatorial number theory archives:

- **Known / Classical (Not Original):** The reduction $F_3(N) \le (c+o(1))N^{1/3}$ with $c=(2/\beta)^{1/3}$ is due to B. Green (*Acta Arith.* **100**, 2001). Rigorous numerical enclosures of $\beta$ are due to Green (2001), Martin–O'Bryant, E. P. White (*Canad. Math. Bull.* **67**, 2024: $0.574636066 \le \beta \le 0.574642912$), and A. Rechnitzer (arXiv:2602.07292, Feb 2026: 128 digits of $\nu_2^2 = \beta$).
- **Apparently Original (No Published Precedent Located):**
  1. The explicit $O(\log N)$ secondary remainder term in $F_3(N) \le c N^{1/3} + (\frac{4\sqrt{2/\beta}}{9\pi\sqrt{3}} + o(1))\log N$ and its modular-energy strengthening (Theorem 1.1).
  2. The two-sided endpoint estimates for $\mu$ combined with inner-edge moment divergence (Theorem 1.3) and the exterior-hole Fourier $L^1$ restriction (Corollary 1.4).
  3. The phase-operator $K_\lambda$ and mandatory spectral atom $p \in (0.0966, 0.324)$ at $2$ (Theorem 1.5).
  4. The four-mode counterexample (Proposition 6.1) and large-spacing finite-site realizability obstruction (Proposition 6.2).
- **Caveat on Priority:** The online index `aixiv.online/problems/erdos-241` cited in the draft was not indexed in web search results. Before submission to a journal, the authors should directly verify whether any modular-energy or logarithmic-remainder entries on that index overlap with Theorem 1.1, and clarify attribution for Theorems 1.1–1.2 (which the checkpoint notes originated in a prior checkpoint).

---

## 4. Verification Boundaries and Provenance

- **Formally Verified (Lean 4 / Mathlib):** As reported by the authors, the five supporting algebraic theorems in `AtomBounds.lean` (`majorant_nonneg`, `majorant_at_two`, `atom_upper`, `atom_lower`, `shell_moments`) compiled cleanly using only standard axioms and no `sorryAx`. These verify only the algebraic/rational consequences in Theorem 1.5 and the shell moments in Proposition 6.2, taking all analytic inequalities as hypotheses.
- **Exact Computational Checks (`verify.py`):** Independently executed during this audit and confirmed to pass (1024-cell rational energy $< 23/40$, rational atom bounds, four-mode counterexample, and exhaustive check of $32{,}767$ subsets of $[15]$ finding $558$ $B_3$ sets).
- **Formally Unverified:** All main analytic theorems (Theorems 1.1–1.5, Corollary 1.4, Propositions 6.1–6.2) rest on traditional mathematical proofs audited in this review and remain unformalized in Lean 4.
- **Non-Rigorous Diagnostics:** `pairs.py`, `explore.py`, and `numerics.txt` provide useful heuristics but establish neither feasibility nor infeasibility.

---

## 5. Publication Recommendation

**Recommendation: Major Revision / Conditional Acceptance** (already substantially addressed by the revised manuscript `erdos_241_revised_paper.tex`).

The paper is **mathematically sound** after the minor repairs above, **transparent** about its AI-assisted workflow and verification boundaries, and **genuinely useful** to researchers working on Erdős Problem #241: Theorem 1.1 gives a sharp, clean $O(\log N)$ secondary bound and modular-energy inequality, while Theorems 1.3–1.5 and Propositions 6.1–6.2 sharply delineate the remaining analytic and operator-theoretic obstructions to breaking the autoconvolution constant $c$. Before final journal submission, the authors should confirm attribution/priority against `aixiv.online/problems/erdos-241` and undergo standard human peer review of the unformalized analytic sections.
