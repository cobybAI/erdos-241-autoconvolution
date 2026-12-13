# Erdős problem 241 | Two restrictions on equality in the autoconvolution bound

Research checkpoint, 13 December 2026. Independent mathematical argument for review. No formal verification or priority claim.

## Result and scope

Let $F_3(N)$ count the maximum possible size of a subset of $\{1,\ldots,N\}$ whose unordered triples, including repetitions, have distinct sums. Put $I=[-1/2,1/2]$. Let $\beta$ be the infimum of $\int|\widehat f|^4$ over probability densities on $I$, and $c=(2/\beta)^{1/3}$. I use $e(t)=\exp(2\pi i t)$ and positive signs for characteristic functions. Integration uses Lebesgue measure unless a measure is specified.

I obtain two necessary conditions for equality. I do not establish a strict improvement over $c$, decide feasibility of the full process, or prove the conjectured constant 1. The strongest conclusion excludes any solution with uniformly integrable normalized exterior power. It also gives the arithmetic restriction (19) on holes in the set of values of $a+b-c$.

* **Theorem 1.** At the inner edge of either exterior band of the cubic residual, the expected power in a frequency window of width $d$ is comparable to $d^{3/2}$. After division by $d^{3/4}$, every fixed smooth observation at this scale tends to zero in probability. For a sharp window or exponential weight the normalized second moments stay bounded away from zero. Thus *every* moment of order strictly above two of these normalized variables diverges. This happens in a single putative stationary limit as $d\downarrow0$. It differs from the major arc removed in constructing this limit.
* **Theorem 2.** A family of compressed multiplication operators defined below must have an atom at 2 in its averaged spectral measure. Its mass $p$ satisfies $0.0966<p<0.324$. The explicit profile inequality (17) below is tighter. The argument uses two exterior bands, an operator depending on the relative phases, and a nonnegative cubic polynomial.
* The proof of Theorem 1 includes two-sided endpoint estimates for the optimizing measure without assuming an explicit density. Neither conclusion follows here from a numerical fit of that density.

Part I gives the input law. Parts II and III prove the new restrictions. Part IV gives a separate audit and a derivation of the input from the integer problem. Equation (19) translates Theorem 1 into a condition on the missing integers just outside the original interval. Part V contains a counterexample, limitations, references and a restart plan. The accompanying exact checker uses integers and rational arithmetic. The search calculations play no role in the limiting arguments.

## I. The equality law

Suppose $n=|A|$ and $n^3/N\to2/\beta$ along a sequence of $B_3$ sets. Let $\mu$ be the limiting empirical law of $a/N-1/2$ and put $\phi(t)=\int e(tx)\,d\mu(x)$. Its fourth-power Fourier energy is $\beta$. The infimum is unchanged for probability measures, by smoothing with a uniform interval and rescaling. Compactness and Fatou give existence. Strict convexity of $z\mapsto|z|^4$, continuity of transforms and Fourier uniqueness give uniqueness. Reflection gives symmetry. Thus $\phi$ is real and even. Write $q=\mu*\mu$, $r=\mu^{*3}$, $h=\mu^{*4}$. In particular $q$ is an $L^2$ probability density, $\|q\|_2^2=\beta$, and $\mu$ has no atoms.

After centering frequencies and taking an independent global uniform phase, there must be a stationary complex process $X$ with $|X|\le2$ and
$$
 \mathbb E\prod_{i=1}^j X(s_i)\overline{X(t_i)}
 = \sum_{\pi\in S_j}\prod_{i=1}^j\phi(s_i-t_{\pi(i)})
 -{\bf1}_{j=3}\frac{2}{\beta}\int_{\mathbb R}
 \prod_{i=1}^3\phi(y+s_i)\overline{\phi(y+t_i)}\,dy,\quad 1\le j\le3. \tag{9}
$$
The last term is omitted for $j<3$. This is equation (9) of the input with the carrier moved to the center. All results in Parts II and III apply to *any* such process for the minimizing measure, independent of its arithmetic origin.

### Regularity and a spectral gap

Here are useful details about the spectral calculus. Use the canonical shift action on the law and let $E_J$ denote the spectral projection of translation onto frequencies in $J$, with $e(t\xi)$ as the time evolution. Mean-square continuity follows from the covariance. One can work with the continuous version obtained by convolution with a Schwartz reproducing kernel equal to one in frequency on $I$. Indeed the resulting process agrees in mean square at each time. Equivalently use the spectral integral on $I$ and its power series, which converges locally uniformly almost surely by summing expected absolute Taylor terms. Boundedness on a countable dense set gives the bound on the whole line. The canonical shift action is strongly continuous on $L^2$ by approximation with bounded continuous cylinder functions. A bounded stationary observable of compact spectral support has sample Fourier support there almost surely, by testing against a countable dense family of Schwartz functions off the support. Products add compact supports, by convolution of compactly supported distributions. The same statements for a band-limited $L^2$ observable follow by testing its almost surely tempered paths (integrate against $(1+t^2)^{-1}$) and using a smooth reproducing kernel. Thus multiplying an $L^2$ vector of compact spectrum by a bounded band-limited vector adds their spectral supports. This also follows by approximating each factor with smooth spectral cuts. Statements involving a half-line acting on an unbounded spectral interval follow by $L^2$ truncation.

Put
$$
 U=|X|^2,\quad H=(U-2)X,\quad V=U^2-2U.
$$
The spectral measures of $U$ and $H$ are respectively
$$
 \delta_0+q(x)\,dx,\qquad 2r(x)(1-r(x)/\beta)\,dx. \tag{11}
$$
For $U$ use the two pairings. For $H$, the four Gaussian pairings with an internal contraction cancel with the linear terms, leaving $2\phi^3$. The subtraction is the autocorrelation of $\phi^3$ times $2/\beta$, giving $2r^2/\beta$ in frequency by Plancherel. Here $\phi^3\in L^2$. The positivity of the resulting spectral measure gives $r\le\beta$ almost everywhere.

In fact $r$ is continuous. Average $\mu$ with its translate by $v$, $0<v<1$. The energy is at least $\beta/(1+v)$, so
$$
 \int(1-\cos^4(\pi v\xi))|\phi(\xi)|^4\,d\xi\le\beta v.
$$
Taking $v=1/(4R)$ gives $\int_{R\le|\xi|\le2R}|\phi|^4\ll R^{-1}$ for $R\ge1$. On this block $\int|\phi|^3\ll R^{-1/2}$ by Hölder. Summing with multiplier $\min(2,2\pi |t|\,|\xi|)$ proves $r\in C^{0,1/2}$. The same argument with fourth powers and the even multiplier $1-\cos(2\pi t\xi)$ gives $\beta-h(t)\ll |t|$. First variation towards any smooth probability density on $I$ gives its integral against $r$ at least $\beta$. Consequently
$$
 r=\beta\ \text{on } I,\qquad 0\le r\le\beta\ \text{everywhere}.
$$
In particular $H=H_++H_-$ has only the two bands $[1/2,3/2]$ and $[-3/2,-1/2]$, without endpoint atoms. Each piece is bounded, since a smooth multiplier separates the bands.

Write $P=E_{(0,\infty)}$ for now. The products $H_+\bar X$ and $\bar H_-X$ have nonnegative frequencies and no invariant component. For example test against a bounded invariant variable $W$, so $WX$ still has spectrum in $I$ and is orthogonal to $H_+$. Use truncation for general invariant tests. Products with a derivative of $X$ have the same property. Projection of $H\bar X=\bar H X=V$ and of $H\bar X'+\bar H X'=(V/2-U)'$ gives
$$
 J=H_+\bar X=\bar H_-X=PV,\qquad
 H_+\bar X'+\bar H_- X'=J'/2-(PU)'. \tag{12}
$$
Primes in Parts I to III are ordinary time derivatives. These identities use no division by $X$.

## II. Theorem 1. Concentration at the inner edge

### Step 1. Endpoint estimates

For sufficiently small $d>0$,
$$
 \mu([1/2-d,1/2])\asymp\sqrt d,\qquad
 \beta-h(d)\asymp d,\qquad
 \int_{1/2}^{1/2+d} 2r(1-r/\beta)\,dx\asymp d^{3/2}. \tag{13}
$$

Indeed $\|q-q(\cdot-d)\|_2^2=2(\beta-h(d))\ll d$. The strip at either end of the support of $q$ therefore has squared $L^2$ mass $O(d)$. All pairs from the rightmost strip of $\mu$ of width $d$ sum into the rightmost strip of $q$ of width $2d$. Cauchy gives the upper bound on the endpoint mass.

For the lower bound, suppose along a sequence that the mass in the last $2d$ is $o(\sqrt d)$. Fix a smooth cutoff $0\le\chi\le1$ supported in $[-2,2]$, equal to one on $[-1,1]$. Take $\nu=\chi((x-1/2)/d)\mu$ and move $\nu$ left by $d$ to obtain a new probability measure $\mu+\Delta$ on an interval of length $1-d$. Write $w=\widehat\Delta$, $m=\nu(\mathbb R)$. We have
$$
 |w(\xi)|\ll m\min(1,d|\xi|),\qquad
 \int_{|\xi|>L/d}|w|^4\ll d/L \quad(L\ge2).
$$
For the tail, $\widehat\nu$ is convolution of $\phi$ with a kernel of modulus $d|\widehat\chi(d\,\cdot)|$. On $|\xi|>L/d$ the part from $|\eta|>L/(2d)$ of $\phi(\eta)$ costs $O((d/L)^{1/4})$ in fourth norm by Young and the dyadic bound. The rest has pointwise bound $C_M d(1+d|\xi|)^{-M}(L/d)^{1/2}$, since summing the block estimates gives $\int_{|\eta|\le R}|\phi|\ll R^{1/2}$. Integrating its fourth power gives $O(d/L)$ with $M\ge2$. Translation costs at most a factor two.

On $|\xi|\le L/d$, $\int |w|^4\ll (L/d)m^4=o_L(d)$ and $\int|\phi|^2|w|^2\ll m^2(1+\log L)=o_L(d)$, by $\int_{R\le|\xi|\le2R}|\phi|^2\ll1$ and the small-frequency factor in $w$. On the rest both integrals are $O(d/L)$ by Cauchy and the tails. The linear term of the energy variation vanishes since $r$ is constant on $I$ and $\Delta$ has mass zero there. The remaining terms are bounded by a constant times these two integrals (use $|\phi||w|^3\le (|\phi|^2|w|^2+|w|^4)/2$). Letting first $d\downarrow0$ along the sequence and then $L\to\infty$ gives energy $\beta+o(d)$, contradicting $\beta/(1-d)$. This proves the lower bound, with a harmless change from $2d$ to $d$.

Now the last $d$ of $q$ has mass at least the square of the mass in the last $d/2$ of $\mu$, hence $\gg d$. The squared translation difference is therefore $\gg d$ by Cauchy on the end strip. Finally
$$
 \beta-h(d)=\int [\beta-r(x+d)]\,d\mu(x)
$$
uses only the last $d$ of $\mu$. Somewhere in the adjacent exterior interval $\beta-r\gg\sqrt d$. The half-Hölder bound extends at least half this deficit to a subinterval of length $\gg d$ there. Since $r\ge\beta/2$ there for small $d$, (13) follows. We will also use $q([-d,d])\ll d\log(2/d)$, writing $q(J)$ for $\int_Jq$. Majorize the interval indicator by a fixed multiple of $\exp(-\pi x^2/d^2)$ and sum the dyadic bounds for $|\phi|^2$ against the transformed Gaussian.

### Step 2. An identity on the upper half-plane

Use four fields with nonnegative spectra
$$
 A(t)=e(t/2)X(t),\quad B(t)=e(t/2)\bar X(t),\quad
 C(t)=e(-t/2)H_+(t),\quad D(t)=e(-t/2)\bar H_-(t).
$$
The letters $A,B,C,D$ are local to this argument. All four have entire extensions, as do the fields in (12). Conjugation here takes place on the real line before continuation. Equation (12) gives
$$
 J=CB=DA,\qquad 2\pi i J=CB'+DA'-J'/2+(PU)'. \tag{14}
$$
For $\operatorname{Im} z>0$ put
$$
 A_d(z)=d^{-1/4}A(z/d),\quad B_d(z)=d^{-1/4}B(z/d),\quad
 C_d(z)=d^{-3/4}C(z/d),\quad D_d(z)=d^{-3/4}D(z/d).
$$

The four families are jointly tight for locally uniform convergence on the open upper half-plane. Indeed for a field with spectral measure $\rho$ the expected squared modulus at $z/d$ equals $\int \exp(-4\pi x\operatorname{Im}z/d)\,d\rho(x)$. Apply (13) on dyadic intervals to get locally bounded second moments after normalization. The submean inequality on larger compact neighborhoods gives bounded expected squared suprema on compact sets. Markov, exhaustion and Montel give tightness, including derivatives by Cauchy's formula. Also $d^{-1}(PU)'(z/d)$ tends to zero locally uniformly in probability. Its second moment is bounded on each such compact set by
$$
 4\pi^2 d^{-2}\int_{x>0} x^2\exp(-4\pi x\operatorname{Im}z/d)q(x)\,dx
 \ll d\log(2/d).
$$
Use the same submean argument. Evaluate (14) at $z/d$ and divide by $d$. The differentiated products on the right and $J'/d$ have a remaining factor $d$ times tight families, since $J(z/d)=d C_d(z)B_d(z)$. Consequently $C_d B_d=D_d A_d\to0$ locally uniformly in probability.

### Step 3. Excluding an identically zero factor

Pass to a subsequential joint limit and, on a further subsequence, take a vague limit $\sigma$ of the rescaled edge measures $d^{-1/2}\mu(1/2-d\,\cdot)$ on $[0,\infty)$, interpreted as rescaled pushforwards. For each fixed $R>0$ the mass in $[0,R]$ is bounded above and below by constant multiples of $\sqrt R$ once $dR$ is small. Passage with slightly enlarged and contracted intervals preserves the bounds. In particular there is no mass at zero and the support accumulates there. The limiting covariance of $B_d$ is
$$
 K(z,w)=\int_0^\infty e((z-\bar w)x)\,d\sigma(x)
$$
by exponential tail control. On any number $k$ of distinct points $z_j=j+i$ this matrix is positive definite, since a nonzero polynomial in $e(x)$ cannot vanish on that support.

Equation (9) gives the Gaussian fourth moment rule for arbitrary linear observations of $B$, including complex evaluations. Use finite linear combinations of real translates and close in mean square, since the fourth moment of every difference is twice the square of its second moment. The evaluations lie in that closure by spectral calculus. Whiten the $k$ observations by the fixed inverse square root of the limiting covariance. Their sum $S_d$ of squared moduli has mean tending to $k$ and variance tending to $k$ by the two pairings. In the limit $\mathbb E(S-k)^2\le k$ by lower semicontinuity. Thus the limiting analytic function is identically zero with probability at most $1/k$ for every $k$. The same proof applies to $A_d$ by symmetry.

The identity theorem for analytic functions now forces both limiting exterior fields to vanish identically almost surely. This proves $C_d,D_d\to0$ locally uniformly in probability along the full limit. Yet $\mathbb E|C_d(i)|^2\asymp1$ by (13), and likewise for $D_d$. These are observations of the same process at every $d$.

### Step 4. Real windows and a weighted estimate

For a smooth compactly supported function $g$ of scaled frequency $x/d$ the normalized observation of $C$ at time zero tends to zero in probability. Indeed it is an integral of $C_d(t+i)$ against a Schwartz kernel whose multiplier undoes $\exp(-2\pi x/d)$ on the support of $g(x/d)$ and includes $g$. First truncate in $t$, then bound the rest uniformly in mean by the kernel's $L^1$ tail and the second moment bound. The same argument applies to $D$. Replacing $g$ by the indicator of $[0,1]$ costs arbitrarily little uniformly in mean square, since normalized spectral densities on compact scaled intervals are bounded by a constant times the square root of scaled frequency, by (11) and the half-Hölder estimate. Thus
$$
 Y_d=d^{-3/4} E_{[1/2,1/2+d]}H,\qquad
 Y_d\to0\text{ in probability},\qquad \mathbb E|Y_d|^2\asymp1. \tag{15}
$$
Here the projection is the corresponding random variable at time zero. For any fixed $M$, $\mathbb E[|Y_d|^2{\bf1}_{|Y_d|\le M}]\to0$ by boundedness and convergence in probability. Hence $\liminf\mathbb E|Y_d|^{2+\epsilon}\gg M^\epsilon$ for every $M$ and $\epsilon>0$. This proves the divergence and the same conclusion for $C_d(i)$.

There is also a quantitative constraint at $i$. At height $1/d$ the derivative of a bounded nonnegative-spectrum field is $O(d)$ uniformly by Poisson extension and the $L^1$ norm of the differentiated Poisson kernel. Apply this to $A,B$ and estimate $C'$ in mean square norm by $O(d^{7/4})$ from its spectral integral. Thus $\|CB'\|_2,\|DA'\|_2,\|J'\|_2=O(d^{7/4})$ at this height, the last by the product rule. By (14),
$$
 \mathbb E|C_d(i)B_d(i)|^2=\mathbb E|D_d(i)A_d(i)|^2\ll d\log(2/d). \tag{16}
$$
After biasing the law by $|C_d(i)|^2/\mathbb E|C_d(i)|^2$, the normalized $B_d(i)$ has vanishing second moment. Biased and original probabilities must be distinguished.

This rules out any saturating integer sequence whose limiting exterior variables have uniformly bounded normalized $L^{2+\epsilon}$ norm along even one vanishing sequence of widths. The original sixth moment estimates for $X$ do not supply this extra hypothesis.

## III. Theorem 2. A necessary atom at 2

Use $M_f$ for multiplication on the shift probability space, $\mathbf1$ for the constant unit vector and, for $\lambda\in I$, put
$$
 L_\lambda=E_{I-\lambda},\quad S_\lambda=E_{(-\lambda,\infty)},\quad
 T_\lambda=L_\lambda M_U L_\lambda,\qquad
 K_\lambda=M_X S_\lambda M_{\bar X}-M_{\bar X} S_\lambda M_X .
$$
Average the ordinary spectral measures of $T_\lambda$ at $\mathbf1$ over $\lambda\in I$. The result has mass one and support in $[0,4]$. This measure on operator eigenvalues and continuous spectrum differs from the spectral measure of the time process. Write $p$ for its mass at $2$. Measurability follows from spectral calculus, using bounded continuous approximants for point projections.

Let $D=\int|x|q(x)\,dx$, $R$ the integral operator on $L^2(I)$ with kernel $q(x-y)$, and $L=\operatorname{Tr}(R^3)$. Define $a=2-2D-2L/\beta$. Then
$$
 \boxed{\quad D/4\le p\le \tfrac12(1-D^2/a),\qquad a>0.\quad} \tag{17}
$$

### Range of the phase operator

Suppress $\lambda$, and measure input frequency after adding $\lambda$. On the part strictly below $-1/2$, both terms of $K$ vanish. Above $1/2$ they agree since $S$ acts as the identity. By self-adjointness $K=L_\lambda K L_\lambda$. Also $-T\le K\le T$ on this band by contraction of $S$. Put $Q=U-2$. In
$$
 L_\lambda M_Q K L_\lambda
 =L_\lambda(M_H S M_{\bar X}-M_{\bar H} S M_X)L_\lambda
$$
the positive exterior band in the left multipliers cannot contribute to the output since the intermediate frequency is strictly positive. With just $H_-$ and $\bar H_+$ left, removing $S$ introduces no contribution. Negative intermediate frequencies give output strictly below the band. For zero intermediate frequency discard the exceptional $\lambda$ for which $-\lambda$ is an eigenfrequency of the shift representation. There are at most countably many by separability. Strict exclusions follow first with a positive margin and then by strong convergence of projections. The result vanishes by $H_-\bar X=\bar H_+ X$, the conjugate of (12). Therefore
$$
 (T-2)K=0,\qquad K^2\le4\,{\bf1}_{\{2\}}(T).
$$
For the second assertion use self-adjointness, the range inclusion and $-T\le K\le T$ on the eigenspace.

For the constant vector, $K\mathbf1$ is a difference of quadratic fields. In frequencies $(u,v)$ of $X,\bar X$ (the latter actual frequency is $-v$), its coefficient is $\mathbf1_{v<\lambda}-\mathbf1_{u>-\lambda}$. Its mean vanishes by symmetry. The other Wick pairing gives
$$
 \|K_\lambda\mathbf1\|_2^2=2F(\lambda)(1-F(\lambda)),\qquad F(\lambda)=\mu([-1/2,\lambda]).
$$
Smooth approximation or the fourth moment isometry justifies the indicators. Integrating counts the expected distance of two independent samples of $\mu$, equal to $D$ by symmetry. This proves the lower bound.

### Three moments and a polynomial certificate

The first three moments $m_j$ of the averaged measure are
$$
 m_1=1,\qquad m_2=2-D,\qquad m_3=6-6D-2L/\beta. \tag{18}
$$
For $m_2$, integrate the mass of $\delta_0+q(x)\,dx$ in $I-\lambda$. For $m_3$ use the third joint moment of $U$ at three times. It is the sum of 1, three pair terms $|\phi(t_i-t_j)|^2$, two cyclic products of the three covariances, and the negative correction in (9).

For a smooth compactly supported multiplier $l$ in place of the two internal projections, use the expectation of $U(0)$ times the squared modulus of the filtered $U$ at zero. Expand by Fourier inversion. The constant term contributes $|l(0)|^2$. With $l=\mathbf1_{I-\lambda}$, each pair term contributes after averaging $1-D$, since two points spaced by a difference of independent $\mu$ samples must lie in $I$. Each cycle uses three independent samples $b_1,b_2,b_3$. The shifts for one orientation are $b_1-b_2,b_1-b_3$ up to relabeling and common sign, since one filter is conjugated. The allowed length is one minus their three-sample range. The range is half the sum of the three pair distances, so each cycle gives $1-3D/2$.

For the correction, the three factors $|\phi|^2$ have transform $q$. The common time integral forces the three frequencies to sum to zero. After averaging the result before its prefactor is
$$
 \int_{I^3} q(x-y)q(y-z)q(z-x)\,dx\,dy\,dz=L.
$$
For rigor, take the Fourier transform of the two-offset function $\int |\phi(w)|^2|\phi(w+s)|^2|\phi(w+t)|^2\,dw$ against Schwartz tests. Approximate $q$ by smooth functions in $L^2$ with support on a fixed compact set. Their triple products in the frequency variables converge in $L^1$ by Cauchy and Young. The inverse transforms converge in $L^3$ by interpolation between $L^2$ and uniform convergence. Thus the identity holds even if $|\phi|^2$ is not integrable. Bounded smooth cutoffs tending to the indicators give the stated formulas by dominated convergence, since boundary sets disappear after averaging. On the probability side the filtered $U$ converges in $L^2$, enough since $U$ is bounded. The integral equals the trace by the Hilbert-Schmidt kernel identity. In particular the correction here is a cycle of three kernels. Replacing it by the integral of $(q*\mathbf1_I)^3$ gives a different answer.

Use the polynomial $x(1-b(2-x))^2/2$, nonnegative on $[0,4]$ and one at $2$. Its expectation is $(1-2bD+b^2a)/2$. Necessarily $a>0$ since $D>0$. Take $b=D/a$ to obtain (17).

### A rational interval independent of a fitted profile

Cauchy against $(1-|x|/s)_+$ gives $1-D/s\le\sqrt{2s\beta/3}$. Put $s=2/(3\beta)$ to obtain $D\ge2/(9\beta)$. Also $R$ is positive since the Fourier transform of $q$ is $|\phi|^2$. Its largest eigenvalue is at least $\langle R\mathbf1,\mathbf1\rangle=1-D$, so $L\ge(1-D)^3$.

Take $B=23/40$. The integer certificate gives $\beta<B$. Split a unit interval into $1024$ equal cells of masses $w_i/W$, with the nonnegative integers from the supplied file and $W=\sum_iw_i$. If $a_j=\sum_iw_iw_{i+j}$ with zero extension, the squared norm of the autocorrelation of this step density is
$$
 \frac{1024}{3W^4}\left(2\sum_{j\in\mathbb Z}a_j^2+\sum_{j\in\mathbb Z}a_ja_{j+1}\right).
$$
This follows by linear interpolation and exact integration on each cell. The checker verifies the strict bound by cross multiplication. White's published upper endpoint also suffices.

Write $y=1-D$ and $y_0=1-2/(9B)$. Then $0<y\le y_0$ and $a\le 2y-2y^3/B$. The function $(1-y)^2/(2y-2y^3/B)$ decreases on this range. The sign of its derivative is the negative of the sign of $B(1+y)-(3-y)y^2$, positive at both endpoints and concave between them. Substitution gives
$$
 0.0966<1/(18B)\le p\le \tfrac12\left(1-\frac{(1-y_0)^2}{2y_0-2y_0^3/B}\right)<0.324.
$$
An atomless operator model therefore cannot realize (9). The interval has positive length and leaves feasibility unresolved.

## IV. Audit of the incoming Theorems A, B and C

I found no fatal defect in the three arguments in the pasted checkpoint. The following is my derivation, including the necessary limiting steps. The leading-constant argument uses only the first smoothing inequality and interior coverage from A. The logarithmic part is included to record the audit. The archived prior code was unavailable, so the finite tests are independent.

### A. Smoothing, near equality and coverage

For an integer $B_3$ set all nonzero ordered differences are unique, by adjoining a fixed element to pair sums. Write $r_A(t)$ for the difference count, $h_A(x)$ for the ordered count of $a+b-c=x$ and $R_A(t)$ for that of $a+b-c-d=t$. On $A$, $h_A=2n-1$ by pair uniqueness. Elsewhere $h_A\le2$ since moving the subtracted entries across two representations and matching multisets forces the same negative entry and the same unordered pair. Hence
$$
 R_A(t)=\sum_{a\in A}h_A(a+t)\le2n+2nr_A(t).
$$
The sharper bound with $2n-3$ in place of the last $2n$ follows too. The triple count gives $n=O(N^{1/3})$ and the same estimate on every interval with its own length.

In this subsection $q$ denotes an integer modulus. Write $E_q$ for the ordered modular pair-sum energy. If nonnegative functions $f_r$ indexed by residues have common support interval of length $M$, masses $m_r$, and finite Fourier combinations $F_j=\sum_r e(-jr/q) f_r$, $M_j=\int F_j$, put $b=m*m*\tilde m$ on the group, $E=\sum b_rm_r>0$. The probability density $\sum b_rf_r/E$ has Fourier fourth power bounded pointwise by $\sum_j|\widehat F_j|^4/(qE)$ by finite Parseval and Hölder, since $\widehat b(j)=|M_j|^2M_j$ and $\sum |M_j|^4=qE$. Integration gives the lower bound $\beta q E/M$ for the combined fourth integral. Positivity of an individual complex twist is unnecessary.

Take a fixed smooth nonnegative mass-one kernel $k$ supported on $[0,1]$, $k_H(x)=k(x/H)/H$, $W=k*k*\tilde k*\tilde k$, $W_H(x)=W(x/H)/H$. Here $H$ denotes a length. Put $s=\sqrt{qn/N}\to0$, $H=Ns$ and $f_r=\sum_{a\equiv r}k_H(\cdot-a)$ over $A$. Let $P_j(\xi)=\sum_a e(-a(\xi+j/q))$, $w=|\widehat k(H\xi)|^4$, $I_j^{(m)}=\int |P_j|^m w$, and in this subsection $I=\sum_j I_j^{(4)}$, $J=\sum_j I_j^{(2)}$. With $B=\beta qE_q/(N+H)$,
$$
 B\le I=q\sum_{q\mid t}R_A(t)W_H(t)\le 2n+2nJ+O(ns^2),
 \qquad J^2\le I W(0)q/H .
$$
The expansion uses character orthogonality, $J=q\sum_{q\mid t}r_A(t)W_H(t)$, and Poisson summation for the kernel mass with error $O((q/H)^2)$, where $q/H=s/n$. Thus $I=O(n)$, $J=O(\sqrt{s})$. At $q=1$ this already gives the leading bound.

For the logarithmic coefficient set $D=I-B$, $d=D/n$, $\ell=\log(1/s)$, $L=\sqrt\ell$. Smoothing again by a uniform interval of length $N/T$, $T\ge1$, costs at most $D+B/T$ in fourth integral. The loss multiplier is at least $1-\pi^{-4}$ for $N|\xi|>T$. Averaging two translates separated by $vN$ instead gives loss multiplier $1-\cos^4(\pi vN\xi)$ and costs at most $D+vB$. Integrate against $dv/v^2$ over $[sL,1]$. For $L\le N|\xi|\le1/(sL^2)$ the integrated multiplier is at least $C_L N|\xi|$, where
$$
 C_L=\int_{1/L}^L(1-\cos^4(\pi y))\,dy/y^2\to3\pi^2/4=C.
$$
The limit follows by expanding into $(1-\cos(2\pi y))/2+(1-\cos(4\pi y))/8$ and using the Dirichlet integral. Cauchy gives $J_{\rm mid}^2\le2q\ell(D/(sL)+B\ell)/(NC_L)$. The core contributes $O(s\sqrt L)$ by its measure. The tail contributes $O(\sqrt{sd}+sL)$ by the first loss bound and $q/H=s/n$. Since $B/n\le2+O(\sqrt{s})$, we get
$$
 B/(2n)\le1+(2/\sqrt C+o(1))s\ell+
 O(\sqrt{sd}+\sqrt{s\ell d/L})-d/2 .
$$
Absorbing both errors with $d/4$ costs $O(s+s\ell/L)=o(s\ell)$. Multiplying by $1+s$ gives A with coefficient $4/(\pi\sqrt3)$ and a retained negative defect. Taking cube roots at $q=1$ gives additive logarithmic coefficient $4\sqrt{2/\beta}/(9\pi\sqrt3)$, using $s\sim\sqrt c N^{-1/3}$ and $\ell\sim(\log N)/3$ along sequences with $n\ge cN^{1/3}$.

Under equality and $q=1$, rescale $\sum_a k_H(\cdot-a)/n$ onto a unit interval to get $g$. Its energy $(N+H)I/n^4$ tends to $\beta$. Weak compactness and Fatou identify the limiting empirical law after centering as the unique minimizer. If $\eta=|1-\beta n^3/(2N)|+s\ell$, the retained defect gives energy $\beta+O(\eta)$. Mix $g$ with the uniform density on its unit interval in proportion $\sqrt\eta$. The Fourier fourth-power Taylor remainder is $O(\eta)$ by Hölder. The derivative is four times the difference between the integral of $g*g*\tilde g$ on this interval and the initial energy. Hence that integral is at least $\beta-O(\sqrt\eta)$. In original coordinates it counts $h_A/n^3$ with weights between zero and one, supported on $[-2H,N+2H]$. Outside $[1,N]$ each count is at most two. Inside, the exceptional set $A$ contributes only $O(n^2)$. It follows that all but $O(N\sqrt\eta+n^2)=o(N)$ points of $[1,N]\setminus A$ have $h_A=2$. No passage from a weak limit to a shrinking interval is involved.

### B. Cutoff in distribution

Use normalized angular measure on the circle, $Z=n^{-1/2}\sum_a e^{iax}$, $U=|Z|^2$, $H=(U-2)Z$, $V=U^2-2U$. Here $'=N^{-1}d/dx$, $\mathcal H$ has multiplier $-i\operatorname{sgn} k$, $\Lambda=\mathcal H\partial$ has multiplier $|k|/N$, and $P$ selects strictly positive modes. Multiset counts give the three moments of $U$ as $1,2-1/n,6-9/n+4/n^2$. Thus $H$ is bounded in $L^2$ and $Z,Z'$ in $L^6$ by Bernstein.

Split $H$ into bands $H_-,H_0,H_+$ at $k\le0$, $1\le k\le N$, $k>N$. The central coefficients are $(h_A(k)-2n1_A(k))/n^{3/2}$. By coverage, replacing their numerators by 2 has $o(1)$ total $L^2$ error. The remaining normalized Dirichlet sum tends to zero in every $L^p$, $1\le p<2$, by the bound $\min(N,1/|\sin(x/2)|)$. Keep its nonvanishing $L^2$ mass for C.

Put $J=H_+\bar Z$, $K=\bar H_- Z$, $A_+=H_+\bar Z'+\bar H_- Z'$. As in (12), $J,K=PV+o(1)$ and $A_+=P(V/2-U)'+o(1)$ in $L^{4/3}$, by the Riesz projection theorem and Hölder with $12/7,6$. Multiply the exact identity $UA_+=J Z\bar Z'+K\bar Z Z'$ by $f'(U)$ and integrate. Assume $f$ bounded Lipschitz, piecewise smooth with finitely many corners, and $uf'(u),\sqrt u f'(u)$ bounded. Errors pair with bounded $L^4$ factors. Taking imaginary parts and integrating the term $\mathcal H V(f(U))'$ by parts gives
$$
 \int(f(U)+Uf'(U)/2)\Lambda V=\int Uf'(U)\Lambda U+o(1).
$$
For $t>4$ take $f=(1-t^2/u^2)_+$, zero at zero, $g=f+uf'/2=1_{u>t}$ and $b=uf'$. The function $2g-b$ is nondecreasing. The form $\int a\Lambda d$ is a positive constant times the double integral of $(a(x)-a(y))(d(x)-d(y))/(N\sin^2((x-y)/2))$ by Fourier expansion. Finitely many jump discontinuities against a smooth factor are allowed by local integrability across each jump. Hence $\int b(U)\Lambda U\le2\int g(U)\Lambda U$. On crossing pairs $V(u)-V(v)=(u-v)(u+v-2)$ with $u>t\ge v$, so $(t-4)\int g(U)\Lambda U\le o(1)$ with nonnegative left side.

For fixed $R$, average $U$ over shifts $[-R/N,R/N]$ to obtain $U_R$. Symmetrizing and comparing the restricted kernel gives $0\le\int g(U)(U-U_R)\ll R\int g(U)\Lambda U$. Unique differences give $\|U_R-1\|_2^2=n^{-2}\sum_{a\ne b}\operatorname{sinc}_0^2(R(a-b)/N)$, where $\operatorname{sinc}_0(z)=\sin z/z$. Pairs closer than $N/\sqrt R$ give $O(R^{-1/6})$ in the limit by the local triple count, all others at most $1/R$. Since $(t-1)\int g(U)\le o_R(1)+\|U_R-1\|_2$, first sending $N$ then $R$ to infinity proves B.

### C. Sixth moment outside the major arc

Take any prescribed $C_N\to\infty$. In circle coordinates $\theta=x/(2\pi)$ choose $b_N\to\infty$ sufficiently slowly with $b_N^3\le C_N$, $b_N^3=o(N)$, so the arcs $D_i$ of radii $b_N^i/N$ about zero, $i=1,2,3$, all capture the same limiting integral of $U^3$. Indeed, at each fixed radius parameter the change of variable $y=N\theta$ and weak convergence give the integral of $(2/\beta)|\phi(y)|^6$ on the fixed interval. Increase the integer parameter in steps after all three errors are below its reciprocal. Then $\|U1_{D_3\setminus D_1}\|_3=o(1)$.

Fix $t>4$, $B=\{U>t\}\setminus D_3$, $m=\int_B U^3$, $u=U1_B$, $v=U1_{D_1}$. B gives $|B|=o(1)$. The central $H_0$ has $o(1)$ norm in $L^2(B)$ since the squared normalized Dirichlet tail is $O(b_N^{-3})$. Also $\|1_B Z\|_2=o(1)$. Therefore $\|1_B(H_++H_-)\|_2^2=m+o(1)$.

Let $P_\pm$ select strictly positive and negative modes, $Q_\pm$ the two exterior bands. Exact support gives $H_\pm=Q_\pm(ZP_\pm U)$. We have
$$
 1_B H_\pm=1_B Q_\pm(1_B Z P_\pm u)+o_{L^2}(1).
$$
To verify it, all projections are uniformly bounded on each fixed $L^p$, $1<p<\infty$, by modulation of the Riesz projection. From an arc of radius $a$ to the complement of radius $b\ge2a$ with $b<1/4$, each norm is $O_p((a/b)^{1-1/p})$ by the inverse-distance kernel bound and Hölder. The kernel estimate follows from Abel regularization of the geometric series. The bounded part of $U-u-v$ gives a bounded $L^3$ output by using $L^6$ for both factors, hence negligible $L^2(B)$, and the annular error is small in $L^3$ before multiplication. For $v$, the first projection is small in $L^3$ outside $D_2$ and the output from inside $D_2$ has negligible leakage onto $B$. For $P_\pm u$ the part multiplied by $Z1_{D_1}$ has negligible leakage, the annulus has small $L^6$ norm for $Z$, and outside $B\cup D_3$ the factor $Z$ is bounded, giving bounded $L^3$ output.

Remove the final restriction to $B$ before using orthogonality of the two output bands. Contraction yields
$$
 m\le\int u(|P_+u|^2+|P_-u|^2)+o(1)
 =\tfrac23m-a\int u^2+a^3/3+o(1)\le\tfrac23m+o(1),
$$
where $a=\int u$. The identity follows by integrating the real part of $(u+i\mathcal H u)^3$, whose mean is $a^3$ by analytic approximation in $L^3$. Thus $m=o(1)$, also outside the larger requested arc.

### Passage to the process

Use a uniform $\theta$ and the shifted sums $Z(2\pi(\theta+z/N))$ with the deterministic factor $e(-z/2)$, then multiply all coordinates by a common independent uniform phase. This gives stationarity even after centering. A subsequence converges in law on continuous paths locally uniformly, since the uniform sixth moments of the fields and their derivatives in $z$ give tightness on compact intervals by Hölder and the fundamental theorem of calculus. B gives the bound simultaneously at rational points and continuity extends it. Matching multisets gives the full Gaussian pairing sums for balanced degrees through three, up to $O(1/n)$ from repeats. A slowly growing central arc makes negligible contributions for degrees one and two by $|Z|\le\sqrt n$. At degree three rescaling on this arc gives precisely the subtraction in (9), first on a fixed interval and then diagonally. The integrals converge absolutely by Hölder. On the complement, C with the radius reduced by the largest fixed shift controls every shifted sixth-power tail. The arithmetic-geometric mean bounds mixed tails by their sum, giving uniform integrability there. Removing the arc does not change the weak limit. This proves (9) for each fixed tuple using the same weak limit.

### An arithmetic consequence. Exterior holes have small Fourier first moment

Here is a version of Theorem 1 entirely about integer sets. Let $0<d<1/2$, and define the right exterior holes by
$$
 O_{N,d}=\{k\in\mathbb Z:N<k\le (1+d)N,\ k\notin A+A-A\}.
$$
Along any sequence with $n^3/N\to2/\beta$ we must have, for fixed sufficiently small $d$,
$$
 \lim_{N\to\infty}\frac{|O_{N,d}|}{N}
 =\frac{1}{\beta}\int_0^d(\beta-r(1/2+u))\,du\asymp d^{3/2},
$$
and
$$
 \lim_{d\downarrow0}\limsup_{N\to\infty}
 \frac{\displaystyle\int_0^1\left|\sum_{k\in O_{N,d}}e(k\theta)\right|\,d\theta}
      {\sqrt{|O_{N,d}|}}=0. \tag{19}
$$
The same statements hold at the left edge by reflection, up to the harmless shift of an endpoint by one. The order of limits matters.

For the count, off $A$ we have $1_{O_{N,d}}=1-h_A/2$ within the strip except for at most $n^2$ diagonal values $2a-b$. The normalized counting measure of $a+b-c$ converges after centering to $r(x)\,dx$, giving the formula, and (13) gives its order. For (19) the full strip contributes $O(\log N)$ to the first moment by the Dirichlet estimate, and the diagonal error $O(n)$ by Parseval.

To treat the remaining sum, pass to a path-limit subsequence as above. In the centered random process the cubic residual has frequencies $k/N-1/2$ with coefficients
$$
 e(k\theta)\,(h_A(k)-2n1_A(k))/n^{3/2}
$$
up to a common random phase. Filtering by a smooth frequency multiplier supported strictly above $1/2$ and evaluating at zero passes to the path limit: truncate the Schwartz time kernel to a compact interval and bound the remaining mean by its $L^1$ tail times the uniform $L^2$ bound for the residual. The filtered variables have uniformly bounded second moment for a fixed filter by Minkowski, so absolute first moments converge. Approximate the strip indicator by smooth cutoffs inside it with boundary layers of width $\epsilon$. The squared error at finite $N$ is $O((\epsilon N+1)/n^3)$ by orthogonality in $\theta$ and $h_A\le2$ there. The limiting error tends to zero by (11). Thus the strip sum of $h_A$ divided by $n^{3/2}$ has limiting first absolute moment $d^{3/4}\mathbb E|Y_d|$.

The final passage is uniform over all possible path limits. Indeed the proof using (13) to (15) works verbatim for any sequence of solutions of (9) with the same $\mu$ and widths $d_j\downarrow0$, since all tightness bounds and the whitening argument use only common moments. In particular $\sup\mathbb E|Y_d|\to0$ over such solutions by bounded second moments. Applying the fixed-width argument on a subsequence attaining each limsup proves (19). This is a restriction on holes of asymptotically maximal sets, not a uniform Littlewood bound for arbitrary subsets of an interval.

## V. Refutations, evidence and restart

### A certified counterexample to a shortcut

The gap equation $P_I((|X|^2-2)X)=0$ and the bound $|X|\le2$ alone do not imply $P_I M_{|X|^2}P_I\le2$. To see this let $t\in(-3.61,-3.60)$ solve $t^3+3t^2-3t-3=0$. The signs at the endpoints differ and the derivative is positive there and throughout. Put $b=6+3t+3t^2$, $w=(1,t,t,1)$ and
$$
 X(x)=\sqrt{2/b}\sum_{j=0}^3 w_j e((j-3/2)x/4).
$$
Use uniform time translation modulo 8 for stationarity. The next cubic frequencies beyond the four displayed ones have modulus at least $5/8$. For the unscaled polynomial the compression to these four modes is Toeplitz with first row $(2+2t^2,2t+t^2,2t,1)$. Applied to $w$ it gives $(3+6t^2+t^3,6t+3t^2+3t^3,6t+3t^2+3t^3,3+6t^2+t^3)=bw$. This proves the projected equation after scaling. With $s=\cos^2(\pi x/4)$ its squared modulus is $8s(4s-3+t)^2/b$, bounded by $8(3-t)^3/(27b)<4$ by elementary differentiation on $[0,1]$. The vector $(1,1,-1,-1)$ has scaled Rayleigh quotient
$$
 \frac{2(3/2+5t^2/2-t)}{b}>2.
$$
All inequalities follow already from the stated rational interval. This example fails the continuous covariance and the full moment rule. It only rules out reasoning from the cubic projection and radius alone.

### An exact limitation on finite polynomial searches

Fix any number $k$ of distinct shifts. Then there is $R_k<\infty$ such that whenever all pairwise spacings exceed $R_k$, the entire truncated rule (9) on these $k$ sites has a representing probability measure on the closed radius-two polydisc. In particular no nonnegative polynomial in the available moment space, including non-sums-of-squares tests, separates these data. This assertion prescribes the marginals at one configuration. It makes no consistency claim across configurations.

Here one needs the one-site value
$$
 m=6-(2/\beta)\int r^2\in(4,6).
$$
Strictness on the left follows from continuity of $r$, its plateau and its drop to zero, using $0\le r\le\beta$ and $\int r=1$. To apply the argument before any putative process is given, use the profile condition $r\le\beta$ as a necessary filter from (11). Equivalently restrict this statement to profiles passing that filter. Nothing in the following construction assumes a joint process exists.

Two laws on squared radius $u$ have first moment 1 and second moment 2. One gives equal probabilities to $0,2$. The other gives probabilities $9/10,1/10$ to $2/3,4$. Their third moments are $4,20/3$. A strict mixture realizes $m$ and gives positive weight to all four radii. Add an independent uniform phase and take the $k$-fold product. This moment point is interior relative to the affine hull of all moment points on the polydisc. Indeed a supporting affine functional vanishing there gives a nonnegative polynomial vanishing on the full support. Average independently over all phases. The result is a polynomial in the squared radii of degree at most three in each variable, vanishing on the Cartesian product of the four-node sets. Repeated univariate interpolation makes this polynomial zero everywhere. Nonnegativity and continuity then force the original polynomial to be zero everywhere, so there is no proper supporting face.

As spacings grow, $\phi(s)\to0$ since $\phi^2$ is the transform of $q\in L^1$. The correction for a tuple involving more than one site tends uniformly to zero by approximating $\phi$ in $L^6$ by a compactly supported function and using Hölder. Every limiting entry is the corresponding product moment. In fact all contractions between different sites disappear, and at degree three the correction survives only if all six factors are at the same site. This gives the assertion by relative interior, since the only affine restrictions on the full list of distinct real monomial coordinates on a polydisc with interior come from polynomial identities and normalization. The phase convention gives zero for unbalanced monomials. This proves an obstruction to a whole class of searches beyond the single-radius inequality (10).

For nearby pairs, pairs.py performs a separate nonnegative least squares search. It averages over simultaneous phase, conjugation and interchange of two coordinates, leaving 13 real coordinates through balanced degree three, including normalization. It uses 33 radii and 49 relative angles and an approximate frequency profile. On the tested shifts from $1/8$ through 8 it found nonnegative combinations with maximum absolute residual below $10^{-12}$ for the approximate targets. At $1/32,1/16$ the residuals were smaller than the observed change in the whole target vector on doubling the quadrature grid, which does not resolve feasibility. The grid drift is not a rigorous error enclosure. These are numerical results only. In particular this experiment does not prove feasibility of any specified pair for the true profile.

### Tests that did not close the gap

1. The single-radius bound (10) from the checkpoint is sound. At total degree two the norm is exactly Gaussian. For multiplication by $X_j$ the subtracted term on each phase degree is an integral of a squared modulus. In one Gaussian variable the largest multiplier quotient for $|G_j|^2$ comes from the radial matrix with rows $(1,1),(1,3)$, hence $2+\sqrt2$. The angular sectors give 2 or 3. Conditioning on the independent Gaussian complement gives the stated slack. I used a phase-dependent operator and its spectral polynomial instead of repeating these tests.
2. Equations (17) and (18) give a nonempty range. The numerical calculation using an eight-term arcsine-weighted fit suggests $D$ near $0.40405$, $L$ near $0.219$ and the range roughly $0.101$ to $0.311$. The finite discrete energy in the search can fall below the continuous infimum. It is not a certified lower bound. The interval $0.0966<p<0.324$ uses only exact inequalities.
3. The exploration script searches projected cubic stationary points by a real Jacobian iteration, checks Toeplitz spectra and tests filtered quadratic directions in the moment form. For the last test, use $Y$ on pairs of centered frequencies whose sum lies in a unit window. Work in Euclidean variables after multiplying coefficients by square roots of the two masses. The two row-contractions form the matrix called L in the script, and the map to the density of the contracted threefold sum forms B. The balanced case reflects the conjugate frequency and Wick-centers the quadratic. Above the identity its block has quadratic part $L^*L-(2/\beta)B^*B$ and coupling to the constant given by the product of square roots of masses. For the holomorphic symmetric quadratic divide its norm squared by the pairing factor two, omit the constant and use $L^*L-B^*B/\beta$. These are quadrature models of (9), explored by power iteration, with neither certified eigenvalue enclosures nor a full polynomial feasibility decision. The sampled quotients and fits are recorded in numerics.txt. A semidefinite solver was unavailable. No SDP infeasibility result is asserted.
4. The main obstacle is now explicit. A random variable equal to $d^{-1/2}$ with probability $d$ and zero otherwise has fixed second moment and tends to zero in probability. This scalar illustration does not supply a solution to (9). It explains why (15) cannot alone contradict (11). A normalized higher moment bound for the edge requires more than the sixth moments in (9). Boundedness of $X$ does not directly bound the shrinking-window output after division by $d^{3/4}$.
5. Cardinality and a vanishing relative Fourier first moment alone are compatible. A consecutive interval of $m$ integers has first moment $O(\log m)$ and second norm $\sqrt m$. An arithmetic contradiction using (19) must use the structure of the missing values.

### Reproduction and provenance

Run the three commands from the directory containing this note. The exact verification uses the Python standard library. The exploratory scripts also use NumPy. I ran all three with Python 3.12 and NumPy 2.3.5 in the research environment. The final digits of the searches can depend on numerical linear algebra.

```text
python verify.py
python explore.py
python pairs.py
```

The supplied positive integer weights are the certificate, so their generation does not require trusting floating point. They were chosen by rounding $10^9\arccos(1-2i/1024)/\pi$ at the cell boundaries and taking consecutive differences. The exact checker also verifies the four-mode counterexample and exhausts all 32,767 nonempty subsets of the first fifteen integers, finding 558 with the triple property. Finite tests do not verify the limiting arguments. No Lean 4 or Lake executable was available. AtomBounds.lean is an uncompiled Mathlib draft for the scalar majorant, the algebraic bounds from the moment inequalities and the shell moments. It takes the analytic inputs as hypotheses. No compilation, proof-assistant verification, axiom audit or external referee review is claimed. The prior ZIP could not be retrieved. I used the complete pasted checkpoint and the Gemini handoff and wrote the code independently.

Literature checked through 13 December 2026, subject to indexing and access limits.

* B. Green, [The number of squares and $B_h[g]$ sets](https://doi.org/10.4064/aa100-4-6), Acta Arith. 100 (2001), 365 to 390. The classical reduction and earlier numerical estimate are discussed by White.
* E. P. White, [An optimal $L^2$ autoconvolution inequality](https://doi.org/10.4153/S0008439523000565), Canadian Mathematical Bulletin 67 (2024), 108 to 121. The published interval includes $0.574636066\le\beta\le0.574642912$.
* A. Rechnitzer, [The first 128 digits of an autoconvolution inequality](https://arxiv.org/pdf/2602.07292#page=16), Theorem 1. Its nonnegative-density lower endpoint begins $0.57463960715151959272$, giving $c$ about $1.51546116978632$. The computation there was not independently rerun. The derivation above does not depend on its high precision.
* [Problem and modular-energy index](https://aixiv.online/problems/erdos-241) and [formal problem statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/241.lean). The former reports other modular results. Neither source formally checks the present arguments. The analytic estimates here do not assume a closed form from the Paley-Wiener literature.
* The phase operator is related to classical Toeplitz and Bezoutian constructions. The search did not locate (13) to (19) in this application. This is not a proof of priority. The asymptotic reduction, uniqueness of a minimizer and the input A, B, C and (9) are not claimed as new work here.

### Next decisive tests

First try to prove a lower bound for the first moment in (19) along some fixed widths tending to zero, using the disjoint translates of distinct positive pairs minus a third entry off $A$. A lower bound by a fixed fraction of the square root of the hole count would contradict equality. Track the order of the two limits. A lower bound tending to zero with the width is insufficient.

On the analytic side, try to prevent loss of the second moment in (15). In particular (16) requires extremely small endpoint observations of $X$ under the exterior-power bias. Controlling correlations with this bias calls for mixed eighth-order information. Any uniformly integrable family of the normalized squared exterior observations along one sequence of widths would suffice. Do not infer uniform integrability from a bound on the unscaled residual.

For an operator search introduce the unknown spectral projection $P_\lambda=\mathbf1_{\{2\}}(T_\lambda)$. It obeys $P_\lambda K_\lambda=K_\lambda$, $T_\lambda P_\lambda=2P_\lambda$, $0\le P_\lambda\le T_\lambda/2$ and $P_\lambda\le1$. Combine these across frequency cuts with positivity of mixed Gram matrices. Testing the averaged first three moments of $T$ alone already gives (17). Further progress needs more relations than this single scalar test.

The current unconditional benchmark remains $c$. Excluding every equality process would imply a strict absolute saving by subsequence compactness. A numerical saving would then require a quantitative version of that exclusion.
