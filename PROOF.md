# The maximal order of representations by three positive cubes under weak Bombieri–Lang

**22 December 2026.** [Rational proof of Lemma 4 and geometric dependencies](RESULTANT.md) · [Exact integer certificate](resultant.py). The resultants replace the entire local argument if desired. The global theorem remains conditional.

**Frank Luis Villarreal Villón** · Research submission · 21 December 2026

**Scope** · Erdős problem 322, cubic growth question. This is a conditional result for one exponent. The fixed-curve theorem and the lower bound are unconditional.  
**Provenance** · OpenAI Codex (GPT-6) developed and wrote this argument and the computations. Separate instances of the same model performed adversarial checks. The submitter selected the research task. No independent human or formal verification of this note is claimed.

## 1. Statement and relation to the problem

For positive integers $n$ and $k\ge 3$, write

$$
r_k(n)=\#\{(x_1,\ldots,x_k)\in\mathbb Z_{>0}^k:\ x_1^k+\cdots+x_k^k=n\},
\qquad M_k(X)=\max_{1\le n\le X}r_k(n).
$$

[Problem 322](https://erdosproblemaday.com/problem/322) asks for growth and, in particular, whether **for every** such $k$ there is a $c_k>0$ for which $r_k(n)>n^{c_k}$ infinitely often. The latter question already has a negative answer reported for $k=4$ [K, pp. 1–2]. We address the finer growth question for $k=3$. Mahler [M] established the exponent $1/12$ as a lower bound along twelfth powers. Erdős and Szemerédi [ES, p. 83, (4)] explicitly raised the matching upper bound.

For $n=m^3$ put $t(m)=\max\{d\ge1:d^4\mid 9m\}$ and define

$$
T(n)=\begin{cases}
\lfloor t(m)/\sqrt[3]{9}\rfloor & n=m^3,\\
0 & \text{otherwise}.
\end{cases}
$$

**Theorem 1.** There are exactly $6T(n)$ distinct ordered positive integral triples of level $n$ obtained from Mahler's rational parametrization and permutations, scaled by the positive cube root of $n$. Unconditionally, on any fixed proper closed subset of the projective plane of directions defined over $\mathbb Q$, the number of remaining triples is $O(n^{1/18})$, with the constant depending on that subset.

The sharper exponent $1/18$ uses either [the resultant proof](RESULTANT.md) or [the local supplement](QUINTIC.md). Omitting both, the same proof gives $1/15$ in the error terms of both theorems, and still gives $1/18$ for noncubes.

**Theorem 2.** Assume weak Bombieri–Lang over $\mathbb Q$ in the form used in [DW, Lemma 4.1]. Uniformly in $n$,

$$
0\le r_3(n)-6T(n)\ll n^{1/18}.
\tag{1}
$$

In particular,

$$
M_3(X)=6\cdot 3^{-1/6}X^{1/12}+O(X^{1/18}).
\tag{2}
$$

The lower bound $M_3(X)\ge 6\cdot 3^{-1/6}X^{1/12}-O(1)$ requires no conjecture. The main term in (1) measures contributions at the scale $n^{1/12}$. It can vanish even when $r_3(n)>0$.

The only recent arithmetic input needed for (1)–(2) is the estimate from [DW] quoted in §5. The authors derive it from weak Bombieri–Lang and cite a recent announced proof of that hypothesis [V]. We keep the implication explicit. We have not audited that proof. The argument below proves a bound for points **on** the exceptional locus left by [DW]. It does not use a second-moment estimate as a pointwise estimate.

## 2. Counting Mahler's family exactly

Write $F(x,y,z)=x^3+y^3+z^3$ and

$$
f(u)=(9u^4,\ 3u-9u^4,\ 1-9u^3).
$$

Expansion gives $F(f(u))=1$ [M, (2)]. All entries are positive exactly for $0<u<9^{-1/3}$. Even allowing a real parameter gives no extra integral triples. If $(x,y,z)=\lambda f(u)$ is positive and integral with $\lambda>0$, then $3u^3=x/(x+y)$ and $\lambda=z/(1-9u^3)$ are rational. Since $\lambda^3=n$, we have $\lambda=m$ a positive integer and $u=(x+y)/(3m)$ rational.

For $u$ in lowest terms, the first scaled entry is integral precisely when the fourth power of its denominator divides $9m$. By prime factorization the denominator must then divide $t=t(m)$. Conversely $u=j/t$ works for all three entries since $t^3\mid9m$ and $t\mid 3m$. The latter follows immediately by taking valuations in $t^4\mid 9m$. The upper endpoint is irrational, so the number of admissible $j$ is $T(m^3)$.

To check disjointness put $h=v_3(u)$. The valuations of the three entries before scaling are

$$
\begin{cases}
(2+4h,\ 1+h,\ 0) & h\ge0,\\
(2+4h,\ 2+4h,\ 2+3h) & h<0.
\end{cases}
$$

The terms compared in each subtraction have unequal valuations. In the first case all valuations are nonnegative and the third is uniquely smallest. In the second all are negative and the third is uniquely largest. Thus the unordered triple identifies $1-9u^3$ and hence $u$. Also $9u^4<3u-9u^4$ in the positive interval. Each parameter gives six distinct orderings with no overlap.

## 3. Low-degree polynomial identities

Mordell [Mo] treated the classical problem of rational polynomial identities of degree at most four. We give a self-contained derivation for the positive range needed in the count. Our proposed contribution concerns the global count and the fixed-curve estimate.

**Lemma 3.** Let $x,y,z\in\mathbb Q[T]$ have maximum degree $e$ with $1\le e\le4$. Suppose $F(x,y,z)=c>0$ is constant and that the three values are simultaneously positive somewhere on the real line. Then $e=4$, $c$ is a rational cube, and after a permutation and a rational affine change of parameter the triple is $\sqrt[3]c\,f(u)$.

**Proof.** The coefficients of $T^e$ have cubed sum zero. Fermat's theorem for exponent three shows one is zero, so we may take $x,y$ of degree $e$ with opposite leading coefficients and $\deg z<e$. Set $s=x+y$, $D=x-y$. Positivity excludes $s\equiv0$. Write $j=\deg s<e$. The identity

$$
s^3+3sD^2+4z^3=4c
\tag{3}
$$

gives $2e+j=3\deg z$ and $j\le e-3$. This excludes $e=1,2$. If $e=3$ then $s$ is a positive constant. The equation $3sD^2+4z^3=4c-s^3$ cannot have nonzero right side. Indeed then $D,z$ are coprime and differentiation forces $D\mid z'$ despite their degrees being 3 and 1. With zero right side $z$ cannot be positive.

For $e=4$ we have $j=1$ and $\deg z=3$. At the rational zero of $s$ we get $z^3=c$. Divide the three polynomials by this positive cube root, set $c=1$ and use their new sum $s=x+y$ as parameter. Express

$$
z=C(s^3+a s^2+b s+h),\qquad Ch=1.
$$

By (3) the leading coefficient $d$ of $D$ satisfies $3d^2=-4C^3$, so $C<0$. With $w=1/s$ put $P=1+aw+bw^2+hw^3$ and $Q=w^4D(1/w)/d$. Equation (3) becomes

$$
R=P^3-Q^2=\frac{4w^9-w^6}{4C^3}.
\tag{4}
$$

Since $Q(0)=1$ and $\deg Q\le4$, $Q$ is the degree-four truncation of $P^{3/2}$. For $A=1+aw/2$ and $B=4b-a^2$ this is

$$
Q=A^3+\tfrac32 A(Bw^2/4+hw^3)+3B^2w^4/128.
$$

The coefficient of $w^5$ in $R$ is $3B(16h-aB)/128$, hence zero. If $B=0$, the coefficient of $w^8$ is $3a^2h^2/16$. This forces $a=b=0$ because $h\ne0$. Otherwise $h=aB/16$ and direct multiplication gives

$$
[w^8]R=-3B^2(B-2a^2)(3B+2a^2)/16384.
$$

For $B=2a^2$ the sixth coefficient is $-a^6/256$, whereas (4) requires a positive number. For $B=-2a^2/3$ the seventh coefficient is $a^7/576\ne0$. Both fail. These coefficient computations are also checked in [verify.py](verify.py).

With $a=b=0$, comparing sixth coefficients gives $3h^2/4=-1/(4C^3)$, hence $C=-1/3$. Now $z=1-s^3/3$ and $D^2=(2s^4/9-s)^2$. Therefore $x,y$ are $s^4/9$ and $s-s^4/9$ in some order. Taking $u=s/3$ proves the lemma. $\square$

## 4. Counting points on fixed curves of directions

A direction $[x:y:z]\in\mathbb P^2(\mathbb Q)$ determines at most one positive triple of level $n$, of projective multiplicative height at most $n^{1/3}$. Decompose the fixed proper subset into geometric components. Zero-dimensional pieces and singular points contribute $O(1)$. A component not defined over $\mathbb Q$ contributes rational points only in its finite intersection with a distinct conjugate. We may therefore work on a fixed geometrically integral curve over $\mathbb Q$ and lift its smooth rational points to the smooth projective normalization.

If the normalization has genus at least two, use Faltings' theorem. At genus one, a rational point, if present, makes the curve elliptic. The height pulled back from the plane is ample, so its logarithmic bound $O(\log(2n))$ gives the same upper bound for a canonical height by ample height comparison. Mordell–Weil and the positive definite height pairing on the free part then give $O((1+\log n)^{r/2})$ possibilities for fixed rank $r$.

At genus zero we may assume a rational point and identify the normalization with $\mathbb P^1$. Its map to the plane is given by integral binary forms $f_1,f_2,f_3$ of common degree $e\ge1$ without a common projective zero. Let $u,v$ be coprime integral parameter coordinates. There is a fixed positive integer $D_0$ divisible by every $\gcd(f_1(u,v),f_2(u,v),f_3(u,v))$. Indeed Bézout identities in the two affine charts, after homogenizing and clearing denominators, show this gcd divides both a fixed multiple of a power of $u$ and a fixed multiple of a power of $v$.

Put $G=F(f_1,f_2,f_3)$. The case $G\equiv0$ contributes nothing. For each triple, primitivity after dividing by the gcd gives

$$
D_0(x,y,z)=a(f_1,f_2,f_3)(u,v),\qquad
a^3G(u,v)=D_0^3n,\qquad a\in\mathbb Z\setminus\{0\}.
\tag{5}
$$

Also $\max_i|f_i(u,v)|\gg\max(|u|,|v|)^e$ by compactness on the real unit square boundary. In particular the parameters have size $O(n^{1/(3e)})$.

**Two distinct roots.** Suppose $G$ has at least two distinct projective roots over $\overline{\mathbb Q}$. Over its fixed splitting field $K$, write a fixed nonzero integral multiple of $G$ as a product of integral linear forms, absorbing any remaining integral scalar into a factor. By (5), each of two independent factors evaluated at $(u,v)$ generates an ideal dividing $(C_0 n)$ for some fixed positive integer $C_0$. For any $\eta>0$ there are $O_\eta(n^\eta)$ such ideals. Indeed the number above a rational integer $N$ is at most $\tau(N)^{[K:\mathbb Q]}$ by prime ideal factorization.

For one ideal, all conjugate absolute values of any candidate generator are bounded above by a fixed power of $2n$, and below by its reciprocal after increasing the power, since the norm is a nonzero integer. Their logarithms lie in a box of side $O(\log(2n))$. In a unit subbox the ratios of generators are algebraic units of bounded conjugate sizes, of which there are only finitely many in $K$. Thus the number of generators per ideal is polylogarithmic. The pair of values determines $u,v$. Allowing a smaller $\eta$ in the two divisor bounds gives $O_\eta(n^\eta)$ triples for any $\eta>0$.

**One root.** The unique root is rational. By an integral unimodular parameter change we may write $G=c v^{3e}$ with $c$ a nonzero integer. Change signs of all three forms if necessary so that $c>0$. Since $v=0$ would force $n=0$, choose the primitive representative with $v>0$. By (5) we have $a>0$ and

$$
a v^e=D_0(n/c)^{1/3}=N.
$$

If $N$ is not an integer there are no triples. For the others $|u|\ll v$, since $a\max_i|f_i(u,v)|\le D_0n^{1/3}$ and $a v^e=N$. There are $O(\varphi(v))$ choices of $u$ coprime to $v$ in this interval. Put $b_e(N)=\prod_p p^{\lfloor v_p(N)/e\rfloor}$. Summing gives

$$
\sum_{v^e\mid N} O(\varphi(v))=O(b_e(N))=O(n^{1/(3e)}).
\tag{6}
$$

For $e\ge6$ this suffices. For all $e$, the polynomials $f_i(T,1)$ have maximum degree exactly $e$ by absence of a common zero at infinity, and attain positive values at $T=u/v$. For $e\le4$, Lemma 3 puts these triples in the counted Mahler family. For $e=5$, [Lemma 4](QUINTIC.md) excludes such a triple. This proves Theorem 1. If one omits Lemma 4, (6) still gives $O(n^{1/15})$ for $e=5$.

Even without the supplement, if $n$ is not a cube then $c$ in the one-root case cannot be a cube. For $X_i=f_i(T,1)$ permute so that $s=X_1+X_2$ has degree $j<e$ as in (3). Every irreducible factor of $s$ has degree divisible by three, since at a root $\alpha$ we have $X_3(\alpha)^3=c$ and $T^3-c$ is irreducible. This also gives $3\mid j$ when $s$ is constant because $j=0$. Thus $2e+j=3\deg X_3$ implies $3\mid e$. Lemma 3 excludes $e=3$, so $e\ge6$ and (6) gives $O(n^{1/18})$.

## 5. Removing the exceptional set

The arithmetic input is the following consequence of [DW, Lemma 4.1] at $k=3$, $d=12$. There is a fixed nonzero $H\in\mathbb Q[x,y,z]$ such that uniformly in the level $N$ and $P\ge1$,

$$
\#\{v\in[-P,P]^3\cap\mathbb Z^3:F(v)=N,\ H(v)\ne0\}\ll P^{1/6}.
\tag{7}
$$

Here weak Bombieri–Lang means that the rational points on every positive-dimensional smooth projective geometrically integral variety of general type over $\mathbb Q$ lie in a proper closed subset. Only (7) is needed for (1) and (2).

Choose a nonzero homogeneous component $H_j$ of $H$. If $H_j(v)\ne0$, the polynomial $H(Tv)$ is nonzero, so $H(iv)\ne0$ for at least one $1\le i\le\deg H+1$. For fixed $i$ apply (7) to the distinct dilates $iv$ with $P=i n^{1/3}$ and $N=i^3n$. Summing this fixed number of bounds costs $O(n^{1/18})$. The remaining directions lie in the fixed proper projective locus $H_j=0$. Section 4 bounds its contribution outside the Mahler family. Combining with §2 proves (1). In particular no knowledge of the coefficients of $H$ is needed.

## 6. The maximum and the limit points

The inequality $t(m)\le (9m)^{1/4}$ gives $6T(n)\le6\cdot3^{-1/6}n^{1/12}$. For $m=9v^4$ we have $t(m)=3v$, so at $n=729v^{12}$ the six permutations of

$$
(j^4,\ 9v^3j-j^4,\ 9v^4-3vj^3),
\qquad j\ge1,\quad j^3<3v^3
$$

give exactly $6\lfloor\sqrt[3]3\,v\rfloor$ triples **in this family**. Taking $v=\lfloor(X/729)^{1/12}\rfloor$ proves the claimed unconditional lower bound for large $X$. The upper bound in (1) gives (2).

In fact the set of limit points, as $n\to\infty$, of $r_3(n)/n^{1/12}$ under (7) is

$$
\{0\}\ \cup\ \{6\cdot3^{-1/6}\delta^{-1/4}:\ \delta\ge1\text{ an integer free of fourth powers}\}.
$$

Indeed write $9m=\delta t(m)^4$. In (1) the normalized error tends to zero and replacing the floor costs $O(n^{-1/12})$. Each fixed $\delta$ occurs along $m=9\delta v^4$, and unbounded $\delta$ has a subsequence tending to infinity. Noncubes give limit zero. As a consequence all sufficiently large strict records must lie among $729v^{12}$, since the other possibilities have a fixed gap from the maximal constant, whereas at record levels $r_3(n)/n^{1/12}=M_3(n)/n^{1/12}\to6\cdot3^{-1/6}$.

## 7. Scope and verification

The fixed-curve estimate, the classification and the family count do not rely on [DW]. Without (7) this proof lacks control outside every prescribed proper projective locus. The bounds are ineffective. The full order of growth across exponents, including the case $k=5$, is outside the result. Allowing zero bases in the cubic problem adds at most $O(\tau(n))$ representations, since for a pair of nonnegative cubes their positive base sum divides $n$ and determines their product and hence at most two ordered pairs.

Run [verify.py](verify.py) and [quintic.py](quintic.py) or substitute [resultant.py](resultant.py) for the second script with Python 3.10 or newer. The second script supplies the finite check for Lemma 4. The first script covers the argument up through degree four. It checks the identities and the coefficient elimination over the rationals and compares finite enumerations. It does not test the deep input (7) or certify an asymptotic by extrapolation.

## References

- **[M]** K. Mahler, [Note on Hypothesis K of Hardy and Littlewood](https://carmamaths.org/resources/mahler/docs/040.pdf), *J. London Math. Soc.* 11 (1936), 136–138, equations (2) and (2′).
- **[Mo]** L. J. Mordell, [On Sums of Three Cubes](https://doi.org/10.1112/jlms/s1-17.3.139), *J. London Math. Soc.* 17 (1942), 139–144.
- **[ES]** P. Erdős and E. Szemerédi, [On the number of solutions of $m=\sum_{i=1}^k x_i^k$](https://www.renyi.hu/~p_erdos/1973-17.pdf), *Proc. Sympos. Pure Math.* 24 (1973), 83–90, especially p. 83, (4).
- **[DW]** M. Davidson and T. D. Wooley, [Bombieri–Lang, Hypothesis K* and Waring's problem](https://hexagonmath.org/pdf/2612.01182v2), Hexagon 2612.01182v2 (2026), Lemma 4.1 and Remark 4.2, p. 9.
- **[V]** OpenAI, [Vojta's conjecture and strong Bombieri–Lang](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026), preprint (2026), Theorem C. The [MIT report](https://math.mit.edu/~drew/vojta/) checks the formal statements at a later revision (d8a83e95f278). It expressly distinguishes this from checking correspondence with the prose.
- **[K]** N. Kuosa, [Pointwise bounds for sums of kth powers when k+1 is prime](https://hexagonmath.org/2612.02499v1), Hexagon 2612.02499v1 (2026), pp. 1–2 and reference 10. This is prior work on the other question in problem 322, not a premise of Theorems 1–2.
