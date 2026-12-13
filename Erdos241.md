# Erdős 241 | A logarithmic remainder and rigidity at the autoconvolution bound

Research checkpoint · 13 December 2026 · AI-generated mathematical argument, not peer reviewed

## 1. Scope

Let $A\subset[1,N]\cap\mathbb Z$ be a nonempty $B_3$ set, $n=|A|$. Sums allow repetitions and identify permutations. Write $E_q$ for the number of ordered quadruples with $a+b\equiv c+d\pmod q$. Throughout, $\beta$ is the infimum of $\int_{\mathbb R}|\widehat f|^4$ over **nonnegative** integrable densities of mass one supported in $[0,1]$. Use $\widehat f(\xi)=\int f(x)e^{-2\pi i x\xi}\,dx$. By Plancherel this functional is $\|f*f\|_2^2$. We have $1/2\le\beta\le 2/3$ by support and the uniform density. Put $c=(2/\beta)^{1/3}$.

**Theorem A.** Uniformly along all sequences with $s=\sqrt{qn/N}\to0$,
$$
\frac{\beta q E_q}{2Nn}\ \le\ 1+\left(\frac{4}{\pi\sqrt 3}+o(1)\right)s\log(1/s).
$$
In particular,
$$
\limsup_{N\to\infty}\frac{F_3(N)-cN^{1/3}}{\log N}\le \frac{4\sqrt{2/\beta}}{9\pi\sqrt 3} .
$$

The coefficient refers to the exact variational constant. A rounded numerical value of $c$ must be rounded upward for use in an upper bound. This result improves a remainder, **not** the leading constant. Theorem B below gives an additional necessary condition on any sequence saturating the leading bound.

### Elementary counts

The $B_3$ property implies the Sidon property by adjoining a fixed element. All nonzero ordered differences are unique. Write $r(t)=\#\{a-b=t\}$, $h(x)=\#\{a+b-d=x\}$ and $R(t)=\#\{a+b-c-d=t\}$. Then $h=2n-1$ on $A$ and $h\le2$ elsewhere. Indeed two representations outside $A$ force the two negative entries to coincide by moving them across the equality and comparing multisets. Inside, the positive pair must contain the specified element. Thus
$$
R(t)=\sum_{a\in A}h(a+t)\le 2n+(2n-3)r(t)\le 2n+2nr(t).
$$
The first inequality holds also for $n=1$. We have $R(0)=2n^2-n$, and $R(t)=4n-4$ for a nonzero difference $t=u-v$. In fact $a+b+v=c+d+u$ forces $u$ into the first pair and $v$ into the second, with the remaining entry common. Counting ordered pairs gives $4(n-2)+4$. Finally $\binom{n+2}3\le 3N-2$, so $n=O(N^{1/3})$.

## 2. Proof of Theorem A

### A vector inequality without a signed-density assumption

For nonnegative compactly supported densities $f_r$ indexed by residues modulo $q$, all on the same interval of length $M$, put $m_r=\int f_r$, $b_r=\sum_{a+b-c=r}m_a m_b m_c$, and $E=\sum b_r m_r>0$. Use the unnormalized finite Fourier transform in the residue variable, denoted by a subscript $j$ on $F_j=\sum_r e^{-2\pi ijr/q} f_r$, and let $M_j=\int F_j$. Then
$$
\sum_j\int |\widehat F_j|^4 \ \ge\ \beta qE/M. \tag{1}
$$
Indeed $u=\sum_r b_r f_r/E$ is a nonnegative density of mass one. The Fourier transform of $b$ is $|M_j|^2 M_j$, and $\sum_j |M_j|^4=qE$. Finite Parseval and Hölder give
$$
|\widehat u|^4
=\left|\frac{\sum_j |M_j|^2\overline{M_j}\widehat F_j}{qE}\right|^4
\le\frac{\sum_j|\widehat F_j|^4}{qE}.
$$
Integrate and scale. No individual complex twist needs a positive density.

### Smoothing and the defect

Fix a smooth nonnegative unit-mass kernel $k$ supported in $[0,1]$. Set $k_H(x)=H^{-1}k(x/H)$, $\widetilde k(x)=k(-x)$, $W=k*k*\widetilde k*\widetilde k$, $K=W(0)=\int|\widehat k|^4$, and $W_H=H^{-1}W(\cdot/H)$. Take $H=\lambda Ns$ with fixed $\lambda>0$. Define
$$
f_r(x)=\sum_{a\in A,\ a\equiv r(q)}k_H(x-a),\quad
P_j(\xi)=\sum_{a\in A} e^{-2\pi ia(\xi+j/q)},\quad w(\xi)=|\widehat k(H\xi)|^4.
$$
Here $E=E_q$. All integrals in this section run over the real line, summed over $0\le j<q$ when indicated. Put
$$
I=\sum_j\int |P_j|^4w,\quad J=\sum_j\int |P_j|^2w,\quad
B=\frac{\beta q E_q}{N+H},\quad D=I-B\ge0 .
$$
Expansion and character orthogonality give $I=q\sum_{q\mid t}R(t)W_H(t)$ and $J=q\sum_{q\mid t} r(t)W_H(t)$. Since $W$ is nonnegative of mass one and its mesh sum obeys $q\sum_{q\mid t}W_H(t)=1+O_k((q/H)^2)$ by Poisson summation, we have
$$
I\le 2n+2nJ+O_{k,\lambda}(ns^2). \tag{2}
$$
Here $q/H=s/(\lambda n)$. Also $\sum_j\int w=Kq/H$, whence $J^2\le IKq/H$. Equation (2) first gives $I=O(n)$ and $J=O(\sqrt s)$. Constants below may depend on the fixed kernel and $\lambda$.

### Reserving the high-frequency loss

The key is to charge the high-frequency part of $J$ to $D$ instead of $I$. Write $I_{>T}$ for the contribution of $|\xi|>T/N$. Smooth all $f_r$ once more with the uniform probability density on $[0,uN]$. This multiplies the fourth-power integrands by $\operatorname{sinc}^4(uN\xi)$ with $\operatorname{sinc}(z)=\sin(\pi z)/(\pi z)$. Applying (1) on the enlarged support yields, for $uT\ge1$,
$$
(1-(\pi uT)^{-4}) I_{>T}
\le I-\frac{\beta q E_q}{N+H+uN}
\le D+uB. \tag{3}
$$
With $u=1/T$ this is $I_{>T}=O(D+n/T)$ for $T\ge1$.

### Integrating the loss to extract a logarithmic coefficient

Write $l=\log(1/s)$, $L=\sqrt l$, $d=D/n$. In addition to (3), average two translates of each $f_r$ at separation $vN$. Using (1) again gives
$$
\sum_j\int(1-\cos^4(\pi vN\xi))|P_j|^4w \le D+vB.
$$
Integrate with $dv/v^2$ for $sL\le v\le1$. On the middle region $L\le N|\xi|\le 1/(sL^2)$, the resulting multiplier is at least $C_L N|\xi|$, where
$$
C_L=\int_{1/L}^L \frac{1-\cos^4(\pi y)}{y^2}\,dy
\to C=3\pi^2/4.
$$
Indeed the numerator is $(1-\cos(2\pi y))/2+(1-\cos(4\pi y))/8$. Use $\int_0^\infty(1-\cos ay)y^{-2}\,dy=\pi |a|/2$ by integration by parts and the Dirichlet integral. The multiplier bound follows by substitution since the transformed integration range contains $[1/L,L]$. By weighted Cauchy and $0\le w\le1$,
$$
J_{\rm mid}^2\le
\frac{2q l}{N C_L}\left(\frac D{sL}+Bl\right).
$$
Here the first factor comes from integrating $1/(C_L N|\xi|)$ over both sides of the middle range for each character. By (2), $B\le (2+O(\sqrt s))n$. Hence
$$
J_{\rm mid}\le (2/\sqrt C+o(1))s l+O(\sqrt{sld/L}).
$$
The core contributes $O(s\sqrt L)$ by Cauchy since its measure summed over twists is $2qL/N$. For the high tail use (3) with $T=1/(sL^2)$ and $u=1/T$, then Cauchy with total weight $Kq/H$. This gives $O(\sqrt{sd}+sL)$. Equation (2) now gives
$$
\frac{B}{2n}\le1+(2/\sqrt C+o(1))sl+
O(\sqrt{sd}+\sqrt{sld/L})-d/2.
$$
Completing the square in $\sqrt d$, the final two terms together are at most $O(s+sl/L)=o(sl)$. Multiply by $1+H/N=1+O(s)$ to prove Theorem A. All errors depend only on $s$ once the auxiliary kernel and $\lambda$ are fixed.

For $q=1$, $E_1=n^4$. It suffices to consider $n\ge cN^{1/3}$, when the inequality first gives $n\sim cN^{1/3}$, $s\sim\sqrt c\,N^{-1/3}$, and $l\sim(\log N)/3$. Taking cube roots gives the stated coefficient, about 0.15238 for natural logarithms. A tempting bounded remainder fails in this argument because the low frequencies can cost $s$ on each of order $\log(1/s)$ scales. In particular $\sqrt{qn/N}=s$, not $o(s)$.

For $qn/N$ bounded below one has $E_q\le 2n^2+O(Nn/q)$ by summing $R(t)\le4n$ over nonzero multiples of $q$ up to $2N$. For $s\to0$ the error $s\log(1/s)$ improves both errors in the handoff, since $(q^2n^3/N^2)^{1/5}=s^{4/5}n^{1/5}$. 

## 3. Interior coverage and matching

Assume from now on $n^3/N\to 2/\beta$. Set $\eta=|1-\beta n^3/(2N)|+s\log(1/s)$ with $q=1$. For the above kernel with $H=Ns$, the same completed-square bound with $-d/4$ retained gives $D/n=O(\eta)$, and hence $I/(2n)=1+O(\eta)$.

Define $S=\{a+b:a,b\in A,\ a<b\}$, $T=1_S*1_{-A}$ on the integers. We claim
$$
\#\{x\in[1,N]\setminus A:T(x)=0\}=O(N\sqrt\eta+n^2).
\tag{4}
$$
To see this, rescale the probability density $\sum_a k_H(\cdot-a)/n$ on $[0,M]$, $M=N+H$, to a density $g$ on $[0,1]$. Then $\int|\widehat g|^4=MI/n^4=\beta+O(\eta)$. Mix $g$ with the uniform probability density $b$ on $[0,1]$ in ratio $1-t:t$. The lower bound $\beta$ for the mixture and expansion at $t=0$ imply
$$
\int_0^1 (g*g*\widetilde g)(x)\,dx\ge\beta-O(\sqrt\eta).
$$
Indeed the derivative is four times the displayed integral minus four times the initial energy. The Taylor remainder is $O(t^2)$ by Hölder and the bounded Fourier fourth norms. Take $t=\sqrt\eta$. This uses only nonnegative variations.

The integral is a weighted average of $h(x)$ divided by $n^3$ with weights between zero and one supported on $[-2H,N+2H]$, by the support of the three kernel copies. On $[1,N]$ we can bound all weights by one. Outside it $h\le2$. Thus $\sum_{1\le x\le N} h(x)\ge2N-O(N\sqrt\eta+H)$. Since $h\le2$ off $A$ and $\sum_{x\in A} h(x)=O(n^2)$, at most $O(N\sqrt\eta+n^2)$ interior values off $A$ fail to have $h(x)=2$. On these ordinary points $h=2$ requires a distinct positive pair. This proves (4) without any hypothesis about shrinking windows.

For a new scale $H'$ satisfying $n/H'\to0$ and $H'/N\to0$, use the same smoothing with $H'$ in place of $H$. Equation (1) gives $I\ge(2-o(1))n$, and Cauchy and (2) give $J=O(\sqrt{n/H'})=o(1)$ and $I\le(2+o(1))n$. Hence
$$
\sum_t(2n+2nr(t)-R(t))W_{H'}(t)=o(n).
$$
Choose $k$ positive on $(0,1)$, so $W$ is bounded below on $[-1,1]$. The fraction of $|t|\le H'$ in $A-A$ is $o(1)$ by the corresponding bound for $J$. On all but $o(H')$ shifts, $R(t)=(2-o(1))n$. For $t\notin A-A$, fix a vertex $a$ and solve $a+b+t=c+d$. The outside representation of $a+t$ determines $b$ and the unordered output pair uniquely if it exists. The resulting input partners form an involution on the matched vertices, allowing fixed points. Each missing vertex loses two counts, each output loop loses one. Reversing $t$ exchanges the roles and controls input loops as well. Thus a matching on $n-o(n)$ vertices survives removal of loops on both sides.


## 4. A phase-sensitive constraint on the minor arcs

**Theorem B.** If $n^3/N\to 2/\beta$, then for every fixed $\epsilon>0$,
$$
\left|\left\{\theta\in[0,1]:\left|\sum_{a\in A}e^{2\pi ia\theta}\right|>(2+\epsilon)\sqrt n\right\}\right|\to0 .
$$
Here bars on a set of frequencies denote Lebesgue measure. This is a hard cutoff in distribution, not a uniform bound and not a tail estimate for the sixth moment.

**Proof.** Use normalized measure on the circle with variable $x=2\pi\theta$. Define $Z=n^{-1/2}\sum_{a\in A}e^{iax}$, $U=|Z|^2$, $H=(U-2)Z$, and $V=U^2-2U$. Primes on functions in this section denote $N^{-1}d/dx$. The circle Hilbert transform $\mathcal H$ has multiplier $-i\,\mathrm{sgn}(k)$. Write $\Lambda=\mathcal H\partial$ with multiplier $|k|/N$, and $P$ for projection on strictly positive modes. We use the classical $L^p$ boundedness of $P$ for $1<p<\infty$ and Bernstein's inequality for trigonometric polynomials ($\|\partial f\|_p\le(m/N)\|f\|_p$ at degree $m$).

By the distinct multiset counts,
$$
\int U=1,\qquad \int U^2=2-1/n,\qquad
\int U^3=6-9/n+4/n^2.
$$
For the last count the multiplicity patterns give $36\binom n3+9n(n-1)+n$. In particular $Z,Z'$ are bounded in $L^6$, and $H$ is bounded in $L^2$.

Split $H=H_-+H_0+H_+$ at modes $k\le0$, $1\le k\le N$, $k>N$. For each $1\le p<2$ we have $\|H_0\|_p=o(1)$. Indeed its coefficients are $(h(k)-2n1_A(k))/n^{3/2}$. On $A$ the numerator is $-1$, and elsewhere in the central interval it equals 2 apart from $o(N)$ exceptions by (4). Replacing all these numerators by 2 thus costs $o(1)$ in $L^2$ by Parseval. The remaining Dirichlet sum divided by $n^{3/2}$ tends to zero in $L^p$ for $p<2$, by the bound $\min(N,1/|\sin(x/2)|)$. Its $L^2$ norm need not tend to zero.

Set
$$
J_+=H_+\overline Z,\qquad K_+=\overline{H_-}Z,\qquad
A_+=H_+\overline{Z'}+\overline{H_-}Z'.
$$
All three have strictly positive modes. In the next identities errors mean $o(1)$ in $L^{4/3}$. Products of $H_0$ with $Z$ or $Z'$ have this size by Hölder with exponents $12/7$ and $6$. Projecting $H\overline Z=V$ and its conjugate shows
$$
J_+=PV+o(1),\qquad K_+=PV+o(1).
$$
Projecting $H\overline{Z'}+\overline H Z'=(U-2)U'=(V/2-U)'$ similarly gives
$$
A_+=P(V/2-U)'+o(1).
$$
The exact product rule in the form
$$
U A_+=J_+ Z\overline{Z'}+K_+\overline Z Z'
$$
allows division-free testing even where $Z$ vanishes.

For a bounded Lipschitz function $f$ on $[0,\infty)$ with $u f'(u)$ and $\sqrt u f'(u)$ bounded, multiply by $f'(U)$ and integrate. We allow finitely many corners, setting derivatives arbitrarily at these points, since $U$ is a nonconstant trigonometric polynomial for $n>1$. The errors in $J_+,K_+$ are paired with quantities bounded in $L^4$ by the bound on $Z'$. The error in $A_+$ has a bounded multiplier. Taking imaginary parts using $2\operatorname{Im}Pg=\mathcal H g$ for real $g$, then integrating by parts on the right, gives
$$
\int (f(U)+U f'(U)/2)\Lambda V
=\int U f'(U)\Lambda U+o(1). \tag{5}
$$
This identity retains the phase information from the two separate exterior pieces.

Fix $t>4$ and use $f(u)=(1-t^2/u^2)_+$ for $u>0$, $f(0)=0$. Then $g=f+u f'/2=1_{u>t}$ and $b=u f'=2t^2u^{-2}1_{u>t}$, interpreted as zero at zero. The function $2g-b$ is nondecreasing. Therefore $\int b(U)\Lambda U\le2\int g(U)\Lambda U$. Indeed the bilinear form for $\Lambda$ is a positive constant times
$$
\frac1N\iint\frac{(a(x)-a(y))(d(x)-d(y))}{\sin^2((x-y)/2)}\,dx\,dy
$$
for $\int a\Lambda d$. This follows by testing Fourier modes or truncating the kernel symmetrically. It applies to the step functions here since their finitely many jumps give integrable differences against smooth $d$ for each fixed $N$. On crossing pairs $u>t\ge v$, $V(u)-V(v)=(u-v)(u+v-2)\ge(t-2)(u-v)$, where $V(u)$ denotes the scalar polynomial. Thus (5) yields
$$
0\le(t-4)\int g(U)\Lambda U\le o(1).
$$

For clarity, the vanishing form does not by itself imply a global tail bound, because of the factor $1/N$. Put $p_N=\int g(U)$ and $U_R(x)=(2R)^{-1}\int_{-R}^R U(x+y/N)\,dy$ for fixed $R>0$. Symmetrizing the integral over a shift $y/N$ gives
$$
0\le\int g(U)(U-U_R)\le O(R)\int g(U)\Lambda U=o_R(1),
$$
where the inequality follows directly by restricting the nonnegative double integral to $|x-y|\le R/N$ and using $\sin^2(z/2)\le z^2/4$.

The Sidon difference property gives exactly, for the symmetric average,
$$
\|U_R-1\|_2^2
=\frac1{n^2}\sum_{a\ne b}\left|\frac{\sin(R(a-b)/N)}{R(a-b)/N}\right|^2.
$$
Pairs with $|a-b|\le N/\sqrt R$ contribute $O(R^{-1/6})$ in the limit superior, by applying the elementary local triple count to each interval of length $2N/\sqrt R+1$ and using $n\asymp N^{1/3}$. The rest contribute at most $1/R$. Hence $(t-1)p_N\le o_R(1)+\|U_R-1\|_2$ tends to zero by letting $N$ tend to infinity first, then $R$. This proves Theorem B. In fact it is enough to assume $n\asymp N^{1/3}$ and the central coverage property (4) with $o(N)$ exceptions.

### What the spectral result does not prove

Equation (5) with a power test would have coefficient $2s/(s+2)$ for $f(u)=u^s$, even if all the required moments were controlled. This tends to 2, not 0. Thus this argument does not lower the cutoff on $U$ to 2. A separate attempted analytic division also fails. At a zero of order $m$ of $U$, an identity of the form $JU'=U(J'/2-B)$ with $B$ analytic need only force a simple zero of $J$. For example $U=z^2$, $J=z$, $B=-3/2$ satisfy it, but $J/U$ has a pole. No claim about an entire quotient is used.

For a weak limit $\mu$ of the empirical measures of $a/N$ and a slowly expanding central arc $|\theta|\le C_N/N$, the contribution to $\int U^3$ on that arc tends along a diagonal sequence to
$(2/\beta)\int_{\mathbb R}|\widehat\mu(\xi)|^6\,d\xi$.
For bounded $C_N=C$ this is a change of variables followed by dominated convergence. Monotone convergence and the total sixth moment then permit the diagonal choice. The corresponding first and second moments on the arc vanish for a sufficiently slow choice by $U\le n$. The necessary minor-arc third moment is consequently $6-(2/\beta)\int|\widehat\mu|^6$. No numerical value of the integral is assumed. Cauchy gives a floor of 4. A cutoff in measure does not control concentration of third moments on exceptional sets. Even at the scalar level, mean 1 and second moment 2 are consistent with laws on $[0,4]$ having third moment strictly above 4. Section 5 handles the concentration issue, leaving the compatibility of the joint moment laws unresolved.


## 5. Removing the sixth-moment escape on the minor arcs

Here we resolve the concentration issue just mentioned. This still leaves the question whether the bounded limiting law described below can exist.

**Theorem C.** Along the same subsequence, take any fixed $t>4$. For any radii $C_N\to\infty$, with $\|\theta\|$ distance to the nearest integer,
$$
\int_{\|\theta\|>C_N/N,\ U>t} U^3\,d\theta\to0 .
\tag{6}
$$
We assume $n^3/N\to2/\beta$ as in Theorem B. No upper bound on the rate of $C_N$ is needed for (6). We prove this first for a slow diagonal cutoff bounded above by the requested one.

Choose $b_N\to\infty$ sufficiently slowly that $b_N^3\le C_N$, $b_N^3=o(N)$ and the three arcs of radii $b_N^i/N$, $i=1,2,3$, all have the same limiting integral of $U^3$, as obtained by the diagonal argument in Section 4. To be explicit, fix $b$ first and require all three errors relative to the corresponding finite integrals to be at most $1/b$, then let the integer $b$ increase in steps. Denote these arcs by $D_1,D_2,D_3$. In particular $\|U1_{D_3\setminus D_1}\|_3=o(1)$. Write
$$
B=\{U>t\}\setminus D_3,\quad m=\int_B U^3,\quad
u=U1_B,\quad v=U1_{D_1}.
$$
We suppress the dependence on $N$. The remainder $U-u-v$ is a sum of a uniformly bounded function and $o_{L^3}(1)$. The set $B$ has measure $o(1)$ by Theorem B. On $B$, $\|H_0\|_{L^2(B)}=o(1)$ by the Dirichlet estimate and the $L^2$ approximation from Section 4 (the normalized squared Dirichlet tail is $O(b_N^{-3})$). Also $\|Z\|_{L^2(B)}=o(1)$ by Hölder. Hence
$$
\|1_B(H_++H_-)\|_2^2=m+o(1). \tag{7}
$$

Use $P_+,P_-$ for the positive and negative frequency projections and $Q_+,Q_-$ for projection on modes above $N$ and at most zero respectively. They are bounded on each fixed $L^p$, $1<p<\infty$, uniformly by modulation and the Riesz projection theorem. Exact support gives $H_\pm=Q_\pm(Z P_\pm U)$. We claim
$$
1_BH_\pm=1_B Q_\pm(1_B Z P_\pm u)+o_{L^2}(1). \tag{8}
$$
Here are details to rule out nonlocal leakage. For any of the four projections, input supported on an arc of radius $a$ about zero has output on the complement of an arc of radius $b\ge 2a$ bounded in $L^p$ by $O_p((a/b)^{1-1/p})$ times the input norm, when $b<1/4$. Indeed away from the support the modulated projection kernel is bounded by a constant times the inverse circle distance (sum the Abel-regularized geometric series); apply Hölder to its input and integrate the distance bound. In (8):

* A bounded part of $U$ gives $P_\pm$ output bounded in $L^6$, hence after multiplication by $Z$ and applying $Q_\pm$ a bounded $L^3$ norm. Restricting to $B$ costs $o(1)$ in $L^2$. An $o_{L^3}(1)$ part gives $o_{L^2}(1)$ directly.
* The term $P_\pm v$ is $o_{L^3}(1)$ outside $D_2$ by separation. Inside $D_2$, its product with $Z$ is bounded in $L^2$ and its $Q_\pm$ projection leaks $o(1)$ in $L^2$ onto $B$.
* In $Z P_\pm u$ the part of $Z$ supported on $D_1$ again gives negligible leakage. The part on $D_3\setminus D_1$ is small in $L^6$. Outside $B\cup D_3$ the factor $Z$ is bounded, so the product is bounded in $L^3$ and the output on $B$ is small in $L^2$.

By orthogonality of the two output bands, (7), (8), and $L^2$ contraction,
$$
m\le\int u (|P_+u|^2+|P_-u|^2)+o(1)
\le \tfrac23 m+o(1).
$$
For the last inequality let $a=\int u$. The function $u+i\mathcal H u$ has only nonnegative modes and mean $a$. Integrating its cube and taking real parts gives $\int u(\mathcal H u)^2=(\int u^3-a^3)/3$, by approximation in $L^3$. Thus the middle integral equals $(2/3)\int u^3-a\int u^2+a^3/3$, at most $(2/3)\int u^3$. This proves (6) first outside $D_3$ and therefore outside the requested arc. Any subsequence has a further weakly convergent subsequence of empirical measures on $[0,1]$, so (6) does not require fixing a profile in advance.

### A bounded moment problem for a possible improvement of the leading constant

Let $\phi(z)=\int e^{2\pi izx}\,d\mu(x)$. Take $\theta$ uniform on the circle and let $X_N(z)=Z(2\pi(\theta+z/N))$. For any finite set of real shifts, take a subsequential joint weak limit $X$. Every coordinate has $|X(z)|\le 2$ almost surely. For $r=1,2,3$,
$$
\mathbb E\prod_{i=1}^r X(s_i)\overline{X(t_i)}
=\sum_{\pi\in S_r}\prod_{i=1}^r \phi(s_i-t_{\pi(i)})
-1_{r=3}\frac{2}{\beta}\int_{\mathbb R}
\prod_{i=1}^3\phi(y+s_i)\overline{\phi(y+t_i)}\,dy .
\tag{9}
$$
The subtraction is used only for $r=3$. Indeed the untruncated moments follow by matching the multisets on the two sides, with repeated-entry overcount $O_r(1/n)$. Remove a slowly growing arc as in Section 4, choosing the diagonal sequence for these finitely many shifts. The central integral follows by scaling, using $n^3/N\to 2/\beta$. The limiting integrals converge absolutely by Hölder. Removing this arc leaves the weak law unchanged. On its complement each shifted sixth power has negligible integral above any threshold $(2+\epsilon)^6$ by (6) with radius reduced by the fixed shift. Hölder or the arithmetic-geometric mean now justifies the moment passage, including mixed products. A common limit on countably many shifts follows by diagonal extraction. One may independently multiply the whole vector by one uniform phase to annihilate unbalanced moments.

Consequently **a finite obstruction to (9) for every admissible extremizing profile would give a strict leading improvement**. A candidate method is to find a real polynomial in the shifted values and conjugates of bidegrees at most $(3,3)$ nonnegative on the closed polydisc of radius 2, whose expectation under (9) is strictly negative. Plain sums of Hermitian squares without the radius constraint miss the new information. No such certificate is claimed here.

For precision about the profile, the limiting measure has energy $\int|\phi|^4=\beta$: the upper inequality follows by Fatou from $MI/n^4\to\beta$ for the smoothed densities in Section 3. For the reverse inequality smooth the limit measure by a uniform interval of length $\delta$, use the lower bound $\beta/(1+\delta)$ and the Fourier multiplier of modulus at most one, then let $\delta\downarrow0$. Strict convexity of the Fourier fourth-power energy gives uniqueness among probability measures on $[0,1]$ by averaging any two minimizers. This requires no density regularity or pointwise positivity for the minimizer.


### An obstruction to direct moment tests

Let $\mathcal L$ be the formal moment rule (9) with the uniform phase convention. For every polynomial $P$ of total degree at most two in finitely many coordinates and their conjugates, and any one coordinate $X_j$,
$$
\mathcal L[(4-|X_j|^2)|P|^2]\ \ge\ (2-\sqrt2)\mathcal L[|P|^2].
\tag{10}
$$
This requires no assumed solution of the moment problem. Indeed let $G$ be a circular complex Gaussian vector with covariance $\phi(s_i-s_j)$. By Gaussian pairing, $\mathcal L[|P|^2]=\mathbb E|P(G)|^2$. The correction to $\mathbb E|G_j P(G)|^2$ in (9) is nonpositive. For each phase degree (number of variables minus number of conjugates) it subtracts the integral of the squared modulus of the corresponding homogeneous degree-three part of $X_jP$ evaluated at the vector $(\phi(y+s_i))_i$, times $2/\beta$. Lower degrees have no correction. Resolve $G$ into the unit-variance variable $G_j$ and independent Gaussian coordinates by orthogonal projection. Holding the latter fixed, multiplication by $|G_j|^2$ in the quadratic form on polynomials of degree at most two has maximum Rayleigh quotient $2+\sqrt2$. In angular degrees $\pm1,\pm2$ the quotients are 2 and 3, and in the radial basis $1, |G_j|^2-1$ its matrix has rows $(1,1)$ and $(1,3)$ since $|G_j|^2$ is exponential of mean one. This proves (10). In particular single-coordinate radius constraints times quadratic squares cannot by themselves witness a contradiction.

## 6. Independent audit of the handoff

* The relative $O(N^{-1/5})$ estimate follows both from Theorem A and directly from the handoff. For $I=\{0,\ldots,L-1\}$ the discrete fourfold smoothing weight has maximum $\sum_{|d|<L}(L-|d|)^2=(2L^3+L)/3$, by autocorrelation. The unit-box lift has an autoconvolution interpolating the discrete coefficients linearly, with no increase of squared norm by convexity. At most $1+2(36L)^{1/3}$ points per center enter the weighted pair sum, by the elementary local count on either side. Substitution gives $n^3\le(2/\beta)(N+L)(1+O(nL^{-2/3}))$ and $L\asymp N^{4/5}$ suffices. Taking the first-order coefficient with the initial $n\le(c+o(1))N^{1/3}$, the two choices in the handoff give about 3.09214 and 2.22603, respectively, for the coefficient of $N^{2/15}$ in cardinality. The corresponding larger rounded constants are valid eventually.
* The modular bound in the handoff holds, and Theorem A gives a smaller error. In the handoff's own proof, the same-residue pair count squared is at most $E_q$ by counting equal differences modulo $q$. For $L$ consecutive multiples of $q$, sum the normalized fourfold weight against $R$. Its central height is $(2L^3+L)/(3L^4)$, and only $O(nL^{1/3})$ nonzero differences at multiples of $q$ in range occur by packing each rescaled residue class. This gives the two advertised estimates with $L$ rounded up. For the lift use (1) on the residue classes of the smoothed sequence convolved with the normalized box of width $q$. Folding produces $\sum_{k\in\mathbb Z}\operatorname{sinc}^4(x+k)=(2+\cos(2\pi x))/3$ by the Fourier series of the periodization (the cubic spline values at integers are $2/3,1/6,1/6$). This removes the nonnegative versus signed ambiguity. The global diagonal $2n^2-n$ rules out dropping the range restriction.
* The Cartesian-product construction fails the pair-sum condition by opposite corners. The proposed replacement $\{1,4,11,20,35\}$ is an integer $B_3$ set by exhaustive checking; $\{1,4,11,20,37\}$ fails. Circle moments cannot simply be copied to a finite cyclic group. If the sixth-profile integral were 0.45133 the corresponding minor-arc number would be about 4.42917, with no certification of that input.
* For the outside-indicator formulation, $2T=h-d$ with $d$ counting $2a-b$. Outside $A$ the diagonal count is at most one and on $A$ it equals one. Thus $\|d\|_{\ell^2}=n$. On $[1,N]$, $T$ equals the interval indicator plus $(n-2)1_A$ except for $o(N)$ holes by (4). Plancherel therefore gives the proposed exterior coupling on arcs away from a slowly expanding central arc, since the normalized interval Dirichlet sum there has vanishing $L^2$ norm. Sections 4–5 avoid needing the coupling as an assumption.

## 7. Research frontier and restart instructions

Search cutoff 13 December 2026. The classical lower constant is 1 (Bose and Chowla, 1962–63). Green's 2001 bound uses $4/7$. White, [Canadian Mathematical Bulletin 67 (2024)](https://doi.org/10.4153/S0008439523000565), gives the lower endpoint 0.574636066, corresponding to 1.51546428. Rechnitzer [arXiv:2602.07292, Theorem 1, p. 16](https://arxiv.org/pdf/2602.07292#page=16) explicitly gives a lower bound beginning 0.57463960715151959272 for nonnegative unit-mass functions. Hence the numerical leading upper constant is about 1.51546116978632, or use 1.515461169787 rounded up. The analytic transfer is proved above. The interval computations were not rerun. No reliance on a Paley–Wiener positivity assertion is necessary.

Hisatsuga, Miyazaki and Pohoata [arXiv:2611.03609, Lemma 3.1](https://arxiv.org/pdf/2611.03609#page=4) give $2n^2+16Nn/q$. The [December 1 abstract indexed under 2612.00905](https://aixiv.online/problems/erdos-241) already reports $2/\kappa$ with fourth-root error, using the probability-density autocorrelation infimum. For real functions autocorrelation and autoconvolution have identical squared norms, so this is $\beta$. [Yu's December 3 abstract](https://aixiv.online/abs/2612.01375) reports $2+16G/\pi^2\approx3.48490749$. Theorem A independently implies both stated energy estimates, with $2/\beta$ approximately 3.48044231. The full Yu PDF was inaccessible, so this does not certify the author's proof. No priority claim for the modular leading constant is warranted. The searches did not locate the logarithmic remainder or the spectral results above. This is not proof of originality. The [problem overview](https://grandchallenge.ai/MATH-PROGRAMME/erdos/problems/0241/) and [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/241.lean) provide context, not a verification of this note.

**Restart.** First referee (1)–(3) and the integrated two-translate argument independently. For a leading improvement attack (5), (6), and (9) together, rather than trying another optimized scalar kernel. Try nonnegative polynomials outside the family (10) or a rigidity theorem for bounded stationary limits satisfying the projected cubic equation. The scalar equation alone has nontrivial examples: for two endpoint modes $Z=a(1+e^{ix})$, $|a|^2=2/3$, the central coefficients of $(|Z|^2-2)Z$ vanish. This example fails the required normalized covariance. A contradiction must use more than this projection alone. No proof of an absolute saving below $c$ has been obtained.

**Verification status.** The companion Node script exhausts all 32,767 nonempty subsets of $[1,15]$, finding 558 $B_3$ sets. It checks representation counts, the sixth moment, modular inequalities and the cubic Hilbert identity on those sets. The analytic arguments are AI-generated and lack formal certification. Neither Lean nor Lake was available on the current command path. No Lean source, compilation, axiom audit or official checker verdict for these results is claimed. Nothing was submitted.
