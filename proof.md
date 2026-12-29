# Time entanglement in a split Dicke pulse

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Take a single ideal pulse from $N=2n$ fully excited emitters with collective decay. Split it on a balanced beam splitter with vacuum in the other port. Condition on exactly $n$ detections in each arm. Even with both photon counts known, the times in the two arms are entangled. How close are the two largest Schmidt probabilities?

## 1. Model and open question

In units of the inverse single-emitter rate, use the normalized symmetric wavefunction
$$
 \Psi_N(t)=\sqrt{N!}\exp\left[-\tfrac12
 \left(\sum_i t_i+\sum_{i<j}|t_i-t_j|\right)\right],\quad t_i\ge0 .
$$
For the underlying emission model see Paulisch et al. [1] and Perarnau-Llobet et al. [2, Eqs. (6)–(7)]. A carrier phase factors out. Indeed in increasing order of times, with $t_0=0$, the rate on gap $t_j-t_{j-1}$ in the intensity is $(N+1-j)j$. These are precisely the collective rates. Their product is $(N!)^2$, so summing over the $N!$ orders gives unit norm.

Write $t=(x,y)$, with $n$ times per arm. The splitter is independent of time. Expanding the creation operators gives identical contributions for all assignments with the chosen counts by symmetry. After conditioning and normalizing the wavefunction is again $\Psi_N(x,y)$. Let $T$ have this kernel on symmetric $L^2([0,\infty)^n)$ and write
$$
 \rho_N=TT^*,\qquad \lambda_1\ge\lambda_2\ge\cdots\ge0
$$
for the one-arm state and its eigenvalues with multiplicity. These are probabilities, the squares of the Schmidt amplitudes.

**Question.** Does $N(\lambda_1-\lambda_2)$ have a finite, strictly positive limit as even $N\to\infty$? Determine its value if so, or prove failure of this assertion. We give a candidate below.

\newpage

## 2. Results submitted for review

Use natural logarithms. Put
$$
 K_k=k(k+1),\quad r_k=\frac{1}{K_k-1+\sqrt{K_k(K_k-2)}}\ (k\ge2),
 \qquad b_k=r_k^2 ,
$$
$$
 A=4\sqrt{6\pi},\qquad D=\frac{A}{e}\prod_{k\ge2}(1-b_k),
 \qquad x_i=\sqrt N\,\lambda_i.
$$
Here $b_k=O(k^{-4})$. Our main estimate holds uniformly for integers $2\le p\le C N^{1/50}$ for every fixed $C>0$:
$$
 \frac1{\sqrt N}\sum_i x_i^p
 =(1+o(1))\,A^{p-1}\frac{\Gamma(p)}{p^{p+1/2}}
       \prod_{k\ge2}\frac{(1-b_k)^p}{1-b_k^p}. \tag{1}
$$
The small exponent is a convenient choice for error control. In particular for every fixed $i$, $x_i\to D$. We prove the finer count, with $P=N^{1/50}$, for any fixed real $u<v$,
$$
 \frac{P}{\sqrt N}\#\{i:x_i>0,\ u\le P\log(D/x_i)\le v\}
 \longrightarrow \frac{|[u,v]\cap[0,\infty)|}{4\sqrt3}. \tag{2}
$$
Individual locations near the very top are unresolved. If the local spacing at the first pair agrees with the density in (2), the candidate gap in Section 1 is $4\sqrt3\,D$. Sparse changes in individual spacings can evade (2).

We also give the limiting distribution when an index is sampled with probabilities $\lambda_i$, the constant in the von Neumann entropy and an exact trace formula at Rényi order $1/2$. The latter controls the contribution of small eigenvalues without imposing any temporal cutoff.

\newpage

## 3. Positive kernel and half moment

Let $v_x(s)=\sum_i{\bf1}_{s<x_i}$ for the times in an arm, using $x$ here as a time tuple. Since $|a-b|=a+b-2\min(a,b)$,
$$
 \Psi_N(x,y)=g(x)g(y)\exp\langle v_x,v_y\rangle,
 $$
$$
 g(x)=(N!)^{1/4}\exp\left[-\tfrac12
 ((n+1)\sum x_i+\sum_{i<j}|x_i-x_j|)\right].
$$
This is a Gram kernel with feature vector $g(x)\bigoplus_{m\ge0}v_x^{\otimes m}/\sqrt{m!}$, starting at the scalar component. Its squared norm integrates to
$$
 \int\Psi_N(x,x)\,dx
 =\frac{\sqrt{(2n)!}\,n!}{\prod_{j=1}^n(n+1-j)(2j-1)}
 =\frac{2^n n!}{\sqrt{(2n)!}} . \tag{3}
$$
Indeed the diagonal exponent is $-\sum x_i-2\sum_{i<j}|x_i-x_j|$. Use the ordered gaps again. The map integrating against the feature vector is therefore Hilbert–Schmidt and vanishes on the orthogonal complement of symmetric functions. Its Gram operator $T$ is positive trace class with trace (3). Thus $\rho_N=T^2$ and (3) equals $\sum_i\sqrt{\lambda_i}$.

## 4. Exact words for integer moments

Let $p\ge2$, $L=2p$ and $M=Ln=pN$. The trace of $T^L$ integrates a cycle of $L$ kernels with a group of $n$ variables at every vertex. This follows also by taking the squared Hilbert–Schmidt norm of $T^p$ and using nonnegative integration. Order all times and record the color of each, namely its vertex. Write $a_l(j)$ for the count of color $l$ among the first $j$ positions and $d_l(j)=a_l(j)-j/L$. All color indices are cyclic.

\newpage

An edge joining $l,l+1$ has $h_l=a_l(j)+a_{l+1}(j)$ of its $N$ variables already seen, hence contributes $(N-h_l)(1+h_l)/2$ to the next gap rate. The sum is
$$
 R_j=\frac{(M-j)(j+p)}p(1-q_j),\qquad
 q_j=\frac{p\sum_l(d_l(j)+d_{l+1}(j))^2}{2(M-j)(j+p)} .
$$
This follows by expanding around $h_l=j/p$. Each word represents $(n!)^L$ assignments. Integrating $M$ gaps, using $q_0=0$ and taking expectation for a uniform word with $n$ of each color gives
$$
 \operatorname{tr}\rho_N^p
 =B_p\,\mathbb E\prod_{j=1}^{M-1}(1-q_j)^{-1},\qquad
 B_p=\frac{(N!)^p p^M\Gamma(p)}{\Gamma(M+p)} . \tag{4}
$$
By Stirling and $\prod_{j=0}^{p-1}(1+j/M)=\exp(O(p^2/M))$,
$$
 N^{(p-1)/2}B_p=(1+o(1))(2\pi)^{(p-1)/2}\Gamma(p)p^{1/2-p}.
 \tag{5}
$$
The errors here and through Section 8 are uniform in the range of (1). In particular $|\log B_p|=O(p\log N)$.

### Excluding rare words

Call a word good if at all cuts $0<j<M$,
$$
 \max_l |d_l(j)|\le N^{0.05}\sqrt{\min(j,M-j)} .
$$
A direct bound on the probabilities of other words would have to compete with the entire product in (4). Instead split the edges into the two alternating perfect matchings. The integrand including all normalizations is the geometric mean of two probability densities, each a product of $p$ independent complete pulse intensities.

\newpage

A bad word implies for some edge and some cut that
$$
 |a_l(j)-a_{l+1}(j)|>N^{0.05}\sqrt{\min(j,M-j)}/L ,
$$
by going around the cycle. Under the matching containing this edge, conditional on the sorted times in each pulse, the two colors on this pulse form a uniform ordering of $n$ signs of each type. The difference is a partial sum with length $h_l$ or, up to sign, its suffix of length $N-h_l$. The shorter length is at most $\min(j,M-j)$. The usual bounded-difference inequality gives probability at most $2\exp(-cN^{0.1}/L^2)$. Indeed when exposing a prefix of length $h\le N/2$, the martingale for the final sum at step $s$ is $(N-h)/(N-s)$ times the sum so far, with differences at most two. The zero-length case is immediate.

Cauchy–Schwarz against the other matching takes the square root of this probability. Summing over $ML$ choices, the contribution to the trace from bad words is at most $\exp(-c' N^{0.06})$ for large $N$. This is $o(B_p)$.

On good words $\max q_j=O(p^2N^{0.1}/M)=O(N^{-0.88})$. Hence $Q=\sum q_j=O(N^{0.14})$ and $\sum q_j^2=o(1)$. It remains to estimate
$$
 \operatorname{tr}\rho_N^p/B_p
 =(1+o(1))\,\mathbb E[{\bf1}_{\rm good}\exp Q]+o(1). \tag{6}
$$

## 5. Gaussian representation

Let $S$ be the cyclic shift of $L$ coordinates, $J$ the orthogonal projection off constants and
$$
 C_L=\tfrac12 J(I+S)^*(I+S)J .
$$
Its eigenvalues off constants are $c_l=1+\cos(\pi l/p)$ for $1\le l<L$. For color $w_i$ at position $i$ put $\xi_i=\sqrt L\,Je_{w_i}$, where $e_l$ are coordinate vectors. Regard these vectors as rows of one array $\xi$.

For $1\le j<M$ and $1\le i\le M$ define
$$
 A_{ji}'=\frac{{\bf1}_{i\le j}-j/M}{\sqrt{j(M-j)}},
 \quad W_{jj}=\frac{j}{j+p},\quad K=(A')^*WA',
 \quad B=A'(A')^* ,
$$
where $W$ is diagonal. On a balanced word the centering disappears, so
$$
 Q=\tfrac12\langle\xi,\mathcal K\xi\rangle,\qquad
 \mathcal K=K\otimes C_L .
$$
The rows of $A'$ have squared norm $1/M$. The diagonal entries of $K$ are at most $O(\log M/M)$ by summing $1/[j(M-j)]$.

The eigenvalues of $B$ are exactly $1/K_k$ for $1\le k<M$. Indeed for $D_0=\operatorname{diag}(j(M-j))$,
$$
 B=D_0^{-1/2}G D_0^{-1/2},\qquad G_{ij}=\min(i,j)-ij/M .
$$
Taking negative second differences with zero boundary values inverts $G$. The inverse of $B$ is similar to $G^{-1}D_0$, which on polynomial values of degree $k-1$ preserves degree and multiplies the leading coefficient by $k(k+1)$. The endpoint zeros come from $D_0$. Degrees zero through $M-2$ span, proving the assertion. Consequently
$$
 0\le\mathcal K\le (1-c/p^2)I
$$
for an absolute $c>0$, by $W\le I$ and the largest nonconstant color eigenvalue.

Take a centered real Gaussian array $g$ of covariance $\mathcal K$. It has zero row and column sums almost surely. The identity $\mathbb E_g e^{\langle g,\xi\rangle}=e^Q$ linearizes the word weight. Set $z_{il}=\sqrt L\,g_{il}$ and write $\|z\|_\infty$ for the maximum absolute entry.

### First cutoff

In this Gaussian expectation for each good word we may impose
$$
 \|z\|_\infty\le N^{-0.36} \tag{7}
$$
with relative error $o(1)$ uniformly. In fact multiplication by $e^{\langle g,\xi\rangle-Q}$ shifts the Gaussian mean to $\mathcal K\xi$. Each $z_{il}$ has variance $O(L\log M/M)=O(\log N/N)$ and its shifted mean is at most $\sqrt{2Q}$ times the original standard deviation by Cauchy–Schwarz. This is $O(N^{-0.43}\sqrt{\log N})$. Gaussian tails and a union bound prove the claim.

Give independent colors in row $i$ probabilities
$$
 \pi_{il}=e^{z_{il}}\big/\sum_h e^{z_{ih}} .
$$
Let $F$ denote the event of exact balance and $\mathbb P_0$ the independent uniform law. Conditioning the uniform law on $F$ gives the desired uniform words. Thus the cutoff expectation in (6) is the Gaussian integral on (7) of
$$
 \left(\prod_i\frac1L\sum_l e^{z_{il}}\right)
 R(z),\qquad
 R(z)=\frac{\mathbb P_\pi(F\ \text{and good})}{\mathbb P_0(F)} .
$$
On (7) the product is $(1+o(1))e^{\|g\|^2/2}$ by Taylor expansion of its logarithm using the zero row sums and $MN^{-1.08}=o(1)$.

\newpage

## 6. Balance under a small tilt

We show $R(z)\le1+o(1)$ on (7) and $R(z)\ge1-o(1)$ on
$$
 \|z\|_\infty\le N^{-0.46}. \tag{8}
$$
Both claims are uniform. This comparison is needed because the number of colors grows and exact balance has small probability.

Choose $\delta=5N^{-0.36}$ for large $N$. Each row is a mixture of the uniform distribution with weight $1-\delta$ and another probability vector with weight $\delta$, since $L\pi_{il}\ge e^{-2N^{-0.36}}$. Make these mixture choices independently, sampling only the residual colors first.

Write $m$ for the number of residual positions and $u_l$ for their counts. The probability that $m>2M\delta$ is at most $e^{-cM\delta}$ by the binomial exponential bound. This is negligible even divided by
$$
 \mathbb P_0(F)=M!L^{-M}/(n!)^L\ge e^{-O(L\log M)} .
$$
For $s=M-m$ and $m\le2M\delta$, the peak multinomial probability of uniform counts on $s$ positions is
$$
 (1+o(1))\,L^{L/2}(2\pi s)^{-(L-1)/2}. \tag{9}
$$
In fact the maximum has counts differing by at most one by exchanging units. More generally (9) holds at any counts $v_l$ summing to $s$ with $|v_l-s/L|\le 2N^{0.4}$. Apply Stirling to $s!L^{-s}/\prod v_l!$. Writing $d=s/L\asymp N$, the errors in the logarithm are bounded by a constant times
$$
 L/d+\sum_l |v_l-d|/d+\sum_l(v_l-d)^2/d=o(1)
$$
by cancellation of the linear term in $\sum v_l\log(v_l/d)$. Relative to the peak at $M$, the factor $(M/s)^{(L-1)/2}=1+o(1)$ since $L\delta=o(1)$. This gives the upper bound even ignoring goodness.

Under (8) the column sums of $z$ vanish, so
$$
 |\mathbb E(u_l-m/L)|=|\sum_i(\pi_{il}-1/L)|=O(MN^{-0.92}/L).
$$
Each $u_l-m/L$ is a sum of independent terms of total variance at most $M\delta=O(N^{0.66})$. Chebyshev and a union bound over $O(N^{0.02})$ colors show that with probability $1-o(1)$ all $|u_l-m/L|\le 2N^{0.4}$. Then the missing counts $n-u_l$ satisfy the broader condition of (9). This proves the lower bound for balance alone.

For goodness use prefixes and suffixes separately of lengths $r\le M/2$. On (8) the absolute expected discrepancy for any color divided by $\sqrt r$ is $O(\sqrt M N^{-0.46}/L)=O(N^{0.04})$. The independent bounded-sum tail bound and a union bound give probability at most $O(ML)e^{-c N^{0.1}}$ for any discrepancy above $N^{0.05}\sqrt r$. On balance these two families test all cuts. The loss divided by $\mathbb P_0(F)$ tends to zero. This proves the asserted lower bound for $R$.

\newpage

## 7. Removing the Gaussian and weights

Multiplication of the Gaussian law by $e^{\|g\|^2/2}$ and normalization gives covariance $\mathcal K(I-\mathcal K)^{-1}\le C' p^2\mathcal K$, with normalization factor $\det(I-\mathcal K)^{-1/2}$. Diagonalization proves this also for singular covariance. Each $z_{il}$ now has variance $O(p^2\log N/N)$. Thus (8) holds with probability $1-o(1)$ by Gaussian tails. Combining both bounds on $R$ with the first cutoff and (6) gives
$$
 \operatorname{tr}\rho_N^p/B_p=(1+o(1))\det(I-\mathcal K)^{-1/2},
$$
using that the determinant factor is at least one.

Let $\mathcal K_0$ use $W=I$. Since $\mathcal K_0\ge\mathcal K$ and the same spectral gap estimate holds for $\mathcal K_0$, replacing $\mathcal K$ by $\mathcal K_0$ costs at most
$$
 C'p^2\operatorname{tr}(\mathcal K_0-\mathcal K)
 \le C'p^2 L\sum_{j<M}\frac{p}{M(j+p)}
 =O(p^3\log M/N)=o(1)
$$
in log determinant. This follows by differentiating along the segment and using the row norms and $\operatorname{tr}C_L\le L$.

## 8. Evaluation

By the two spectra of Section 5 the resulting factor is
$$
 \prod_{k=1}^{M-1}\prod_{l=1}^{2p-1}
 \left(1-\frac{1+\cos(\pi l/p)}{K_k}\right)^{-1/2}.
$$
Extending to all $k$ costs $O(p/M)$ in its logarithm. At $k=1$ the factors are reciprocal sines, with product $4^{p-1}/p$ by evaluating $(z^{2p}-1)/(z-1)$ at one after factoring over the roots of unity. For $k\ge2$ use
$$
 1-\frac{1+\cos\theta}{K_k}=
 \frac{|1-r_k e^{i\theta}|^2}{(1+r_k)^2}.
$$
The product at fixed $k$ becomes
$$
 \frac{(1+r_k)^{2p-1}(1-r_k)}{1-r_k^{2p}}
 =\left(\frac{1+r_k}{1-r_k}\right)^{p-1}
   \frac{(1-b_k)^p}{1-b_k^p}.
$$
The first ratio squared is $k(k+1)/[(k-1)(k+2)]$, whose product from two to infinity telescopes to three. Combining with (5) proves (1).

\newpage

### Check at order two

For example at $p=2$ only two color eigenvalues of one contribute, giving the additional factor
$$
 \prod_{k\ge1}\frac{K_k}{K_k-1}
 =\Gamma(1-\alpha)\Gamma(2+\alpha)=\frac{\pi}{\sin(\pi\alpha)},
 \qquad \alpha=(\sqrt5-1)/2
$$
by factoring $K_k-1=(k-\alpha)(k+1+\alpha)$ and applying the gamma reflection formula. Thus $\sqrt N\,\operatorname{tr}\rho_N^2\to\pi^{3/2}/(2\sin(\pi\alpha))$.

## 9. Counting near the edge

For any growing $p$ in the allowed range, (1) and Stirling give
$$
 \sum_i(x_i/D)^p\sim\frac{\sqrt N}{4\sqrt3\,p}. \tag{10}
$$
Here $\prod_{k\ge2}(1-b_k^p)^{-1}\to1$ by summability. Put $m=\lfloor P\rfloor$ and $y_i=(x_i/D)^m$. The measures
$$
 \frac m{\sqrt N}\sum_i y_i\delta_{y_i}
$$
converge weakly to Lebesgue measure on $[0,1]$ divided by $4\sqrt3$. Indeed their moments of order $j\ge0$ tend to $1/[4\sqrt3(j+1)]$ by (10) with $p=m(j+1)$. Bounded first moments give tightness and higher moments allow passing each moment to a subsequential limit by truncation. The moment bounds exclude mass above one, and polynomials are dense on the resulting compact interval. This argument works for finite measures since their masses also converge.

Restrict to the interval with endpoints $e^{-mv/P}$ and $e^{-mu/P}$. The limiting measure has no atoms there and $1/y$ is bounded nearby. Integrating with that weight gives (2), since $m/P\to1$. In particular for every fixed $i$ the limit inferior of $x_i$ is at least $D$. Equation (10) with $p=m$ gives $x_1\le D\exp(O(\log N/P))$. This proves convergence and
$$
 0<\lambda_1-\lambda_2=O(N^{-1/2-1/50}\log N).
$$
Strictness follows since the kernel of $\rho_N$ is strictly positive. A real top eigenfunction cannot change sign, as taking its absolute value would strictly increase the quadratic form. Such an eigenfunction has a strictly positive representative up to sign by the eigenvalue equation. Two orthogonal ones are impossible.

\newpage

## 10. Sampling an eigenvalue

Let $U$ be a mean-one exponential, $Z$ a standard real normal, and let $J_k$, $k\ge2$, have probabilities $(1-b_k)b_k^j$ at $j=0,1,\ldots$. Take all these variables independent. Under the sampling rule $\Pr(I=i)=\lambda_i$, we have
$$
 x_I\ \Longrightarrow\ X=A\,U e^{-U-Z^2/2}
                  \prod_{k\ge2}(1-b_k)b_k^{J_k}. \tag{11}
$$
Almost surely only finitely many $J_k$ are positive. The moments of $X$ of order $p-1$ are exactly the main terms in (1) by elementary integration and geometric sums, also valid at $p=1$. The bound on $x_1$ and $X\le D$ give weak convergence by polynomial approximation.

The entropy with natural logs therefore satisfies
$$
 \begin{aligned}
 -\operatorname{tr}(\rho_N\log\rho_N)-\tfrac12\log N
 &\longrightarrow \tfrac32+\gamma-\log A\\
 &\quad+\sum_{k\ge2}\left[-\log(1-b_k)
                  -\frac{b_k}{1-b_k}\log b_k\right],
 \end{aligned}
$$
where $\gamma$ is Euler's constant. Indeed the left side is the expectation of $-\log x_I$. Equation (3) gives
$$
 \mathbb E x_I^{-1/2}=N^{-1/4}\operatorname{tr}T
 \longrightarrow (\pi/2)^{1/4}.
$$
This bounds the small-$x$ tail of the logarithm uniformly since $\sqrt x|\log x|\to0$ at zero. The other tail is bounded by Section 9. Now use $\mathbb E\log U=-\gamma$ and the geometric means in (11).

As a consistency check, (11) gives $\mathbb E X^{-1/2}=(\pi/2)^{1/4}$ independently. The factors are $A^{-1/2}$, $\sqrt{2\pi}$, $\sqrt2$ and the product of $\sqrt{(1+r_k)/(1-r_k)}$, which is $3^{1/4}$.

\newpage

## 11. What the estimate misses

The conditional state describes an entire set of $n$ times at each site. The leading two weights quantify how uniquely one can pick a most probable joint temporal mode in a single arm. In a projection onto any normalized $n$-photon wavefunction in that arm the largest success probability is $\lambda_1$. Requiring orthogonality to the maximizing wavefunction reduces this optimum by the gap. The calculation holds at fixed output counts throughout.

The density in (2) suggests extrapolating to a spacing of $4\sqrt3/\sqrt N$ in $\log(D/x_i)$, giving the proposed scale and coefficient. Here is a limitation of that inference. Replace just the largest two probabilities by their average plus and minus $N^{-2}$ times half their original difference. This artificial spectrum preserves their sum and order. For any $p$ of (1) the change to the power sum is at most $2x_1^p$. Taking $h=\lceil 2 C N^{1/50}\rceil+2$ in (10) gives $(x_1/D)^p=O((\sqrt N/P)^{1/2})$ uniformly for $2\le p\le CP$. Meanwhile (1) bounds the sum of $(x_i/D)^p$ below by a constant times $\sqrt N/p$. Thus the relative change tends to zero throughout the range while the rescaled gap tends to zero. This tests the information in (1) alone. The modified spectrum need not come from the pulse. Neither the uniform estimate nor the exact half moment here determines the first spacing by our argument.

The supplementary checks use rational finite systems, determinant products and bounds on the infinite constants. They do not extrapolate a gap from a few pulses. The question and the asymptotic claims are our own and are offered for review.

\newpage

## 12. Finite checks of the gap

These checks use exact fractions with no quadrature over time. Let $s_p=\operatorname{tr}\rho_N^p$. Compute $s_1,\ldots,s_6$ by integrating ordered gaps. From state $a$ of the color counts, sum the values at $a+e_i$ over colors not yet full and divide by $R_j$. At the full state return one. Multiply the initial value by $(N!)^p(n!)^{2p}$. For $p=1$ count the same edge twice. Dihedral symmetry permits caching one value for each orbit. Each choice of color in the recursion retains its full multiplicity.

Let $e_p=(s_p^2-s_{2p})/2=\sum_{i<j}(\lambda_i\lambda_j)^p$. Both lists of nonnegative numbers satisfy the elementary maximum bounds
$$
 \frac{s_6}{s_5}\le\lambda_1\le s_6^{1/6},\qquad
 \frac{e_3}{e_2}\le\lambda_1\lambda_2\le e_3^{1/3}
$$
when $e_2>0$. Indeed a moment ratio is a weighted average and any individual power is at most the sum. Outward rational bounds from these tests give
$$
 \begin{array}{c|ccc}
 N&\lambda_1&\lambda_2& N(\lambda_1-\lambda_2)\\ \hline
 2&(0.9567878,0.9567879)&(0.03360,0.03452)&(1.8445,1.8464)\\
 4&(0.909497,0.909500)&(0.06958,0.07168)&(3.3512,3.3597)
 \end{array}
$$
The program **verify.py** checks the inequalities and rejects 22 modifications. A separate implementation in **independent.py** propagates uniform sampling without replacement on the uncompressed count grid using $q_j$ in (4). It agrees on all six moments at $N=2$ and the first four at $N=4$. It also checks the bridge and color spectra in small cases.

Finally **constants.py** gives $6.30168<D<6.30169$ and an entropy shift between $-0.69212$ and $-0.69211$. For the omitted log product and entropy sum after index $m$, use $b_k\le k^{-4}$, $-\log(1-b)\le 2b$ and monotonicity of $-b\log b$ here. The respective absolute tails are bounded by the integrals from $m$ to infinity of $2/x^4$ and $(2+8\log x)/x^4$. The corresponding spacing candidate is about $43.65934$. None of these interval checks proves the candidate.

\newpage

### Sources

The [earlier mode storage problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/9374) uses the same input after time dilation. That task projects every photon into a common one-particle subspace. Here an entire output arm is traced out.

[1] V. Paulisch, M. Perarnau-Llobet, A. González-Tudela and J. I. Cirac, [Quantum metrology with one-dimensional superradiant photonic states](https://arxiv.org/abs/1805.00712v2), on the collective photonic state.

[2] M. Perarnau-Llobet, A. González-Tudela and J. I. Cirac, [Multimode Fock states with large photon number: effective descriptions and applications in quantum metrology](https://arxiv.org/abs/1910.03323v2), Eqs. (6)–(7) and the Dicke example.
