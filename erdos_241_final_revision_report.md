# Final Targeted Revision Report: Erdős Problem #241 GitHub Preprint

**Date:** December 13, 2026

**Intended Release:** Public GitHub Research Preprint (unrefereed)

**Deliverables:** `erdos_241_revised_paper.tex` (17 pages, compiled with `lualatex` with zero errors, zero warnings, and zero overfull boxes) and `erdos_241_revised_paper.pdf`.

## 1. Technical Repairs in Section 2.2 (Proof of Theorem 1.2(i))

### Issue 1: Incompatible Derivative and Boundary Conditions on $f_\delta$

* **Defect identified:** The prior draft requested a smooth nondecreasing $f_\delta \in C^\infty([0,\infty))$ satisfying simultaneously $f_\delta(u) = 0$ on $[0,t]$, $f_\delta(u) = 1 - t^2/u^2$ on $[t+\delta,\infty)$, and $0 \le f_\delta'(u) \le 2t^2/u^3$ everywhere. Because $f_\delta'(t) = 0 < 2/t$ by smoothness, integrating over $[t, t+\delta]$ forces $f_\delta(t+\delta) < \int_t^{t+\delta} (2t^2/u^3)\,du = 1 - t^2/(t+\delta)^2$, making those conditions mutually incompatible.

* **Repair implemented:** Fix any $t_0 > 4$, set $\delta := \min\bigl((t_0 - 4)/2,\, 1\bigr) \in (0,1]$ and $t := t_0 - \delta > 4$ (so $t + \delta = t_0$). Choosing a smooth nondecreasing cutoff $\chi \in C^\infty(\mathbb{R})$ with $\chi = 0$ on $(-\infty,0]$ and $\chi = 1$ on $[1,\infty)$, we set $\chi_\delta(u) := \chi((u-t)/\delta)$ and define
  

  $$
  f_\delta(u) := \int_0^u \frac{2t^2}{s^3}\,\chi_\delta(s)\,ds \qquad (u \ge 0).
  $$

  
  This $f_\delta$ is explicitly in $C^\infty([0,\infty))$, vanishes on $[0,t]$, is bounded and nondecreasing, and satisfies the $\delta$-uniform derivative bounds $0 \le u f_\delta'(u) \le 2$ and $0 \le \sqrt{u} f_\delta'(u) \le 2/\sqrt{t} < 1$, ensuring the $o(1)$ error in (13) is uniform in $\delta$.

* **Exact consequence for** $g_\delta := f_\delta + \frac{1}{2}u f_\delta'$**:** Direct differentiation yields $g_\delta'(u) = \frac{t^2}{u^2}\chi_\delta'(u) \ge 0$, so $g_\delta \in C^\infty([0,\infty))$ is smooth, nondecreasing, vanishes on $[0,t]$, and equals the constant $1 - c_\delta$ on $[t_0,\infty)$, where $0 \le c_\delta := \int_t^{t+\delta} \frac{2t^2}{s^3}(1-\chi_\delta(s))\,ds \le 2\delta/t \le 1/2$ (hence $1/2 \le 1 - c_\delta \le 1$).

### Issue 2: Invalid Dominated Convergence Treating $1/\vert{}x-y\vert{}$ as Integrable on $\mathbb{T}^2$

* **Defect identified:** The prior draft sent $\delta \downarrow 0$ to pass to the discontinuous indicator $g = \mathbf{1}_{U>t}$ inside the singular double integral $\iint_{\mathbb{T}^2} \frac{(a(x)-a(y))(d(x)-d(y))}{N\sin^2((x-y)/2)}\,dx\,dy$, claiming dominated convergence because $\vert{}x-y\vert{}^{-1}$ is integrable on $\mathbb{T}^2$. That claim is false: $\vert{}x-y\vert{}^{-1}$ has a codimension-$1$ singularity along the diagonal $x=y$ in $\mathbb{T}^2$ and is not integrable.

* **Repair implemented:** Keeping $\delta = \min((t_0-4)/2, 1) > 0$ **fixed**, all functions $f_\delta(U), g_\delta(U), U, V$ lie in $C^\infty(\mathbb{T})$. For any real-valued $a, d \in C^\infty(\mathbb{T})$, Lipschitz continuity bounds the integrand uniformly off the diagonal by $\pi^2\Vert{}a'\Vert{}_\infty\Vert{}d'\Vert{}_\infty$, and Fubini + Parseval + the Fejér kernel identity $\int_{\mathbb{T}} (1-\cos(k\theta))\sin^{-2}(\theta/2)\,\frac{d\theta}{2\pi} = 2\vert{}k\vert{}$ rigorously yield the exact bilinear form
  

  $$
  \int_{\mathbb{T}} a\,\Lambda d = \frac{1}{4N}\iint_{\mathbb{T}^2} \frac{\bigl(a(x)-a(y)\bigr)\bigl(d(x)-d(y)\bigr)}{\sin^2((x-y)/2)}\,\frac{dx}{2\pi}\frac{dy}{2\pi}.
  $$

  
  Because $g_\delta$ is constant on $[0,t]$ and nondecreasing, whenever $g_\delta(u) \ne g_\delta(v)$ we have $\max(u,v) > t$, hence $u + v > t$, giving the pointwise inequality $(g_\delta(u)-g_\delta(v))(V(u)-V(v)) \ge (t-2)(g_\delta(u)-g_\delta(v))(u-v) \ge 0$ everywhere on $[0,\infty)^2$. Integrating against the nonnegative kernel directly yields $(t-4)\int_{\mathbb{T}} g_\delta(U)\Lambda U \le o(1)$, and comparing with the flat shift-average kernel $U_R$ gives $\frac{1}{2}(t-1)\mathbb{P}(U > t_0) \le o_R(1) + \Vert{}U_R - 1\Vert{}_2$, proving $\mathbb{P}(U > t_0) \to 0$ without ever taking $\delta \downarrow 0$ or integrating a singular kernel.

## 2. Direct Examination of `https://aixiv.online/problems/erdos-241` and Originality Audit

Direct inspection of `https://aixiv.online/problems/erdos-241` on December 13, 2026 revealed **three unrefereed preprints** by **Yi Yu** (none formalized in Lean, none human peer-reviewed):

1. **`aiXiv:2612.00774`** (Dec 1, 2026; Zenodo DOI `10.5281/zenodo.24718953`): $E_q(A) \le (4 + O((qn/N)^{1/4}))nN/q$ as $qn/N \to 0$, with conditional occupancy threshold $1/\sqrt{2}$.

2. **`aiXiv:2612.00905`** (Dec 1, 2026; Zenodo DOI `10.5281/zenodo.24732468`): $E_q(A) \le (2/\kappa + O((qn/N)^{1/4}))nN/q$ as $qn/N \to 0$ (where $\kappa = \beta$), with explicit bound $2/\kappa \le 3.485$ and occupancy threshold $\sqrt{\kappa}$.

3. **`aiXiv:2612.01375`** (Dec 3, 2026; Zenodo DOI `10.5281/zenodo.24765695`): $E_q(A) \le (C_* + O((qn/N)^{1/4}))nN/q$ with $C_* = 2 + 16G/\pi^2 < 3.49$ ($G$ Catalan's constant).

**Originality and Priority Findings:**

* **Overlapping leading term (attributed in revised Section 1.1 and References):** The leading-order modular pair-sum energy bound $E_q(A) \le (2/\beta + O((qn/N)^{1/4}))nN/q$ (remainder $O(s^{1/2})$, where $s = \sqrt{qn/N}$) was already posted in Yi Yu's unrefereed preprint `aiXiv:2612.00905` (December 1, 2026). All three preprints are now explicitly cited in Section 1.1 and the bibliography.

* **No overlap found for the logarithmic remainder theorem or equality restrictions:** Neither `aixiv.online/problems/erdos-241` nor the indexed mathematical literature contains the improved modular-energy remainder $(\frac{4}{\pi\sqrt{3}}+o(1))s\log(1/s)$ (improving $O(s^{1/2})$), the unconditional $q=1$ bound $F_3(N) \le cN^{1/3} + (\frac{4\sqrt{2/\beta}}{9\pi\sqrt{3}}+o(1))\log N$, the equality-process reduction (Theorem 1.2), the inner-edge concentration / exterior-hole restriction (Theorem 1.3 and Corollary 1.4), the mandatory spectral atom at $2$ (Theorem 1.5), or Propositions 6.1–6.2.

## 3. Editorial, Disclosure, and Scope Updates

* **Removed unsupported claims of sharpness or novelty:** Replaced "sharpens" in Section 1.1 with "refines" and added explicit statements that no claim is made regarding sharpness of the $O(\log N)$ rate or its constant, nor any improvement in the leading constant $c$.

* **Updated AI attribution and release framing:** Updated the title block, running header, and page-1 disclosure box to frame the document as an unrefereed **Public GitHub Research Preprint**, explicitly crediting **GPT-6.3 Astra** for mathematical discovery and **Gemini** for independent mathematical auditing, technical repairs, literature checks, and manuscript preparation.

* **Preserved verification boundaries:** Explicitly maintained the separation between (i) the **five Lean 4/Mathlib-verified supporting algebraic theorems** in `AtomBounds.lean` (standard axioms only, no `sorryAx`), (ii) the executed exact rational/finite checks in `verify.py`, (iii) the **unformalized analytic proofs** (Theorems 1.1–1.5, Corollary 1.4, Propositions 6.1–6.2), and (iv) the non-rigorous numerical diagnostics in Section 6.3.

## 4. Remaining Limitations

1. **Formal verification boundary:** Only the five algebraic/combinatorial helper theorems in `AtomBounds.lean` are formally verified in Lean 4; all main analytic theorems remain unformalized and have not undergone external human peer review.

2. **Erdős Problem #241 remains open:** Neither the leading constant $c = (2/\beta)^{1/3}$ nor the feasibility of the limiting moment law (3) is decided.

3. **Unrefereed prior preprints:** Yi Yu's aiXiv preprints (`2612.00774`, `2612.00905`, `2612.01375`) are themselves unrefereed; priority comparisons are based on their posted dates and abstracts on `aixiv.online/problems/erdos-241` as of December 13, 2026.