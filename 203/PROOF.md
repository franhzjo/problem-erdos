# A conditional sampling bound for finite prime covers in Erdős problem 203

**22 December 2026.** [Joint lift, six-prime example and subfamily accounting](JOINT-LIFT.md). The bound of 6,550 strengthens the earlier 1,200 for the same pure class.

**Frank Luis Villarreal Villón · 21 December 2026 · Partial result for review**

OpenAI Codex developed the argument, text and software at the submitter's request. The computation below uses integer arithmetic. This note claims neither human refereeing nor a formal proof.

## 1. Statement

[Erdős and Graham's problem](https://www.erdosproblems.com/203) asks whether some positive integer $m$ coprime to 6 makes $2^k3^\ell m+1$ composite for all integers $k,\ell\ge0$.

For a prime $p>3$ put $H_p=\langle 2,3\rangle\subseteq\mathbb F_p^\times$ and $e_p=|H_p|$. A **row** is the set of integer pairs satisfying

$$
2^k3^\ell=t_p\pmod p,\qquad t_p\in H_p.
$$

A pure finite cover uses at most one row per prime and covers all nonnegative pairs. This is equivalent to covering all integer pairs by periodicity. The word *pure* excludes additional sets covered by algebraic factorizations.

**Theorem.** Every pure finite cover needs at least **6,550 distinct primes greater than 3**. At least **4,824** of its primes must have orders outside the set $E$ of Section 6. This set contains every integer from 1 to 60,000 and 4,318 further orders. In particular the latter 4,824 primes must each have joint order greater than 60,000.

To see the relevance, for $p\nmid m$ the target for divisibility is $-1/m$ modulo $p$. A missing target gives an empty row. Neither 2 nor 3 helps in the interior $k,\ell\ge1$. If finitely many prime divisors suffice there, the same periodicity gives a pure cover. Conversely, a pure cover allows us to impose $m\equiv-t_p^{-1}\pmod p$ for every chosen prime and $m\equiv1\pmod6$. The Chinese remainder theorem gives such an $m$ larger than every chosen prime, so all divisors are proper.

The question allows divisors to vary without a finite list. The theorem therefore leaves the existence question open.

### Background

The [October reports and reader submissions](https://erdosproblemaday.com/problem/203) discuss the lattice interpretation and fixed pools. We use the initial mod-36 reduction and small-coordinate line deletions of [Nguyễn Tuấn Ngọc](https://github.com/tuanngocfun/open_solving/blob/3696c5e1078f78bc57ed55fb153dae42257d4e50/erdos-203/combined-screen/README.md). His [cardinality note](https://github.com/tuanngocfun/open_solving/blob/3696c5e1078f78bc57ed55fb153dae42257d4e50/erdos-203/combined-screen/notes/MOD36_CARDINALITY1200.md) and [the portal's December 10 review](https://erdosproblemaday.com/submission/vcmt52) give 1,200 primes and the pure order cutoff 35,000. His separate result on hybrid covers is outside our scope.

Our adaptation of the [distortion method of Balister, Bollobás, Morris, Sahasrabudhe and Tiba](https://arxiv.org/abs/2211.01417) exposes prime coordinates sequentially. We use a bound on pairs of *different* active rows, compute the possible overlap via determinants, and split each pair's cost between its two primes. This yields a certificate for arbitrary subfamilies as well as for the whole tested pool. No priority claim is needed for the argument.

## 2. Coordinates and the initial distribution

Fix any proposed finite cover. Work modulo a common multiple of all its orders, the tested orders, 36, 5 and 7. The Chinese remainder theorem splits each exponent into prime-power coordinates. At a prime $q$ the random variable is a **pair** of residues, one for each exponent.

Since $H_p$ is cyclic, a row is a primitive linear congruence $ak+b\ell=c\bmod e_p$, with $\gcd(a,b,e_p)=1$. For a divisor $s$ of $e_p$, projection uses $2^{e_p/s},3^{e_p/s}$ in a group of order $s$. For prime-power $s$, one of these two elements has order $s$. Use it as generator and find the exponent of the other by finite enumeration. This gives coefficients normalized to have one entry 1. Combine them for composite $s$ by CRT. Changing the generator multiplies both coefficients by a unit and preserves the fibers up to relabeling. The function `form` implements this calculation.

For the four anchor primes we get

| $p$ | $e_p$ | form |
|---:|---:|:---|
| 5 | 4 | $k+3\ell$ |
| 7 | 6 | $4k+5\ell$ |
| 13 | 12 | $k+4\ell$ |
| 19 | 18 | $k+13\ell$ |

Give any absent anchor an arbitrary target. Translate the pair so that the first two targets are 0. All 24 pairs of targets occur as images of translations modulo 36. The stabilizer has 18 distinct images on the last two forms. Enumerating its orbits on the $12\cdot18$ remaining offset pairs gives the twelve representatives $(i,j)$ with $0\le i<2$, $0\le j<6$. The code checks this by scanning all $36^2$ translations and marking entire orbits. A translation only changes the other offsets, which are arbitrary.

Choose the pair modulo 36 uniformly on the mask $M$ avoiding all four specified targets. Lift its 2- and 3-primary components uniformly to all higher digits. Independently, at each of $q=5,7$ choose a uniform pair avoiding one line modulo $q$. Use the projected row for $p=11$ at 5 and $p=29$ at 7, inserting arbitrary offsets if needed. Lift uniformly. These six primes now have zero hit probability. At 5 or 7, a single transverse line still has probability $1/q$ since it loses exactly one of its $q$ points. A parallel line has probability at most $1/(q-1)$. For arbitrary constraints the pointwise inflation at either coordinate is at most $q/(q-1)$.

For a visible primitive form $f$ of modulus $g\mid36$ write

$$
A_M(f)=g\max_t |\{x\in M:f(x)=t\}|/|M|.
$$

For an individual row with $g=\gcd(e_p,36)$, this is an upper bound on the amplification at 2 and 3 relative to uniform measure. Conditional on any compatible visible pair, every further required digit equation has a unit coefficient and hence the same fraction of lifts. Thus a remaining tested row with only factors $2,3,5,7$ in its order costs at most $A_M(f)/e_p$ multiplied by $q/(q-1)$ for each of 5 and 7 dividing its order where its projection is parallel to the deleted line. Sum these initial costs.

## 3. Choosing the remaining coordinates

Call a row tested if its order belongs to $E$. **Only the tested rows actually present in the proposed cover** are used to select the conditional distributions below. The bounds will use a larger table independent of that choice.

Expose the remaining prime coordinates $q\ge11$ in increasing order. Define

$$
r_q=\begin{cases}
\lfloor(q+1)/3\rfloor & 11\le q\le31,\\
\min(16,\lfloor q/4\rfloor)&q>31,
\end{cases}
\qquad C_q=q/(q-r_q).
$$

Also put $r_5=r_7=1$ and $C_q=q/(q-1)$ there. Group tested rows by the largest prime factor $q$ of their order. At this step the earlier congruences of row $i$ have modulus $d_i=e_i/q^{v_q(e_i)}$. Write $I_i$ for their indicator and $w_i=q^{1-v_q(e_i)}$. Set $D=\sum_i w_i I_i$ in the current group.

Given all previous coordinates, the active rows together occupy a fraction $u\le D/q$ of the uniform $q$-coordinate. Each active row uses the fraction $1/q^{v_q(e_i)}$ by primitivity. Put as much mass as possible on the complement under the pointwise density cap $C_q$. Concretely, use uniform measure on the complement if its size suffices. Otherwise give the complement density $C_q$ relative to uniform and distribute the remainder uniformly over the union. This also works when the complement is empty. The union receives mass

$$
(1-C_q(1-u))_+\le\frac{(D-r_q)_+}{q-r_q}.
$$

This step preserves the law of all previous coordinates. If a group is empty take the uniform law.

**Pair inequality.** For $x_i\in[0,1]$ and integer $r\ge1$,

$$
\left(\sum_i x_i-r\right)_+\le
\frac{1}{2r-1}\sum_{i<j}x_ix_j .
$$

Indeed take independent Bernoulli variables of means $x_i$, with sum $N$. For integer $N$ the difference $\binom N2-(2r-1)(N-r)$ is $(N-2r)(N-2r+1)/2\ge0$. The binomial coefficient is nonnegative. Take expectations and use convexity of the positive part. This proof covers fractional weights. The actual activation indicators need no independence.

Apply this pointwise with $x_i=w_iI_i$. The expected cost of the $q$-group is at most

$$
\sum_{i<j}\frac{w_iw_j\,\Pr(I_i=I_j=1)}{(2r_q-1)(q-r_q)} .
$$

If even the full group has at most $r_q$ rows its cost is zero, as $D\le r_q$.

## 4. Bounding a simultaneous activation

For uniform pairs and two primitive forms $(a,b),(c,d)$ modulo $s,t$, respectively, a compatible pair of congruences has probability

$$
\frac{\gcd(s,t,ad-bc)}{st}.
$$

The index of the image in $\mathbb Z/s\times\mathbb Z/t$ is the gcd of the maximal minors of the integer matrix with columns $(a,c),(b,d),(s,0),(0,t)$. This is the Smith normal form index formula. The minors give $\gcd(ad-bc,sc,sd,ta,tb,st)$, which simplifies as stated by primitivity. Incompatible offsets give probability zero. One may compute the gcd factor prime by prime, reducing each pair of forms modulo the common prime power. Independent unit rescalings do not affect this factor.

For $s=d_i,t=d_j$ call the numerator $G_{ij}$. Relative to this uniform bound, each earlier coordinate $h\ge5$ dividing $d_i d_j$ costs a factor at most $C_h$ **once**. Indeed, integrate from the latest constrained coordinate backwards. Given any past, the local probability of its specified intersection is bounded by the corresponding uniform fraction times $C_h$. Unconstrained coordinates sum out with factor 1. This argument applies even though later choices depend on earlier ones.

At 2 and 3 let $f,f'$ be the projected forms modulo $g=\gcd(d_i,36)$ and $g'=\gcd(d_j,36)$. For $\gcd(d_i,d_j)$ divisible by 8 or 27, simply take $B_{ij}=1296/|M|$, the pointwise density cap of the initial law on these coordinates. Otherwise take

$$
B_{ij}=\frac{gg'}{\gcd(g,g',\det(f,f'))}\,
\frac{\max_{a,b}|\{x\in M:f(x)=a,\ f'(x)=b\}|}{|M|}.
$$

In the latter case, at each of 2 and 3 at most one equation reaches beyond the visible digits. Every compatible visible pair has the same fraction of lifts because the one remaining equation has a unit coefficient there. The displayed ratio compares the largest masked probability of a visible pair with its uniform probability from the index formula. The cruder first case avoids assuming a constant lift fraction for two simultaneous higher equations.

Substitution, using $w_i/d_i=q/e_i$, gives the following upper cost for each unordered pair in a group:

$$
U_{ij}=\frac{q^2G_{ij}B_{ij}}{e_i e_j(2r_q-1)(q-r_q)}
\prod_{\substack{h\mid d_i d_j,\ h\ {\rm prime}\\ h\ge5}} C_h.
$$

## 5. A cap for untested orders

For every order $e$ dividing the chosen common modulus, each row of that order has hit probability bounded above by

$$
\frac{b_{\gcd(e,36)}}{1000e}
\prod_{\substack{q\mid e,\ q\ {\rm prime}\\q\ge5}} C_q .
$$

The same backward integration proves this, using the initial single-form bound. The integers in the table dominate $1000 A_M(f)$ for every mask and every primitive form of the given modulus. The certificate scans all such forms up to multiplication by units.

| $g$ | 1 | 2 | 3 | 4 | 6 | 9 | 12 | 18 | 36 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $b_g$ | 1000 | 1406 | 1211 | 1487 | 1678 | 1211 | 1753 | 1678 | 1753 |

For $e\ge500000$ the bound is at most $1/26000$. Indeed $C_q\le8/5$ for all $q\ge5$. With at most five such distinct prime factors use $26000(1753/1000)(8/5)^5<500000$. With $t\ge6$ such factors, $e\ge5\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23^{t-6}$. This exceeds $26000(1753/1000)(8/5)^t$ at six and the ratio increases.

## 6. Certificate and conclusion

Define $E$ to contain $1,\ldots,60000$ and those $60000<e<500000$ for which the bound in Section 5 strictly exceeds $1/26000$. The latter test uses integer cross multiplication. It selects 4,318 additional orders, the largest 197,340. For every $n\in E$ the software divides

$$
\gcd(2^n-1,3^n-1)
$$

by all listed primes with $e_p\mid n$, to full multiplicity. Each residual must be 1. Any missing prime of order $n$ would survive at $n$. Trial division checks primality. The power tests at $e_p$ and at $e_p/h$ for every prime $h\mid e_p$ certify the exact joint order. The two files contain 9,299 and 1,110 rows. The 10,409 tested primes are not subject to any a priori size cutoff.

For each offset representative, sum the initial and pair costs on the full table, obtaining $W$. Round each rational coefficient **up** to units of $10^{-14}$ before multiplying by its nonnegative mask factor, then round the total up to the same precision. The largest result is $81449602065400/10^{14}$, at $(1,0)$ and $(1,2)$. It bounds the hit probability of any tested subfamily under its own sampling law because all coefficient bounds are nonnegative and independent of the subfamily. Thus the number of untested primes in a cover must be at least

$$
\left\lceil26000(1-0.81449602065400)\right\rceil=4824.
$$

For a stronger total count, give each tested prime its own initial cost, if any, and half the cost of each incident pair, using the same rounded coefficients. Call this full-table charge $z_p$. Give each of the six avoided primes charge zero. A pair actually counted for a subfamily has both endpoints present, so the sum of full-table charges on the present primes dominates the subfamily bound. For a proposed cover of size $K$ the union bound now gives

$$
1\le K/26000+\sum_{p\ {\rm tested}} (z_p-1/26000)_+ .
$$

The verifier stores each charge as $b_p/L$ with $L=2\cdot10^{14}|M|$. It checks that the sum of all numerators agrees with twice the unsimplified sum used for $W$ before final rounding. Thus an integer lower bound on $K$ is

$$
26000-\left\lfloor\frac{\sum_p(26000b_p-L)_+}{L}\right\rfloor .
$$

The minimum over the twelve representatives is **6,550**. [The transcript](certificate.txt) lists every case. This proves the theorem by the finite computations specified above.

## 7. Reproduction and limitation

Run both commands in a clean copy with standard Python 3.11 or later. The first command is the longer one.

~~~sh
python verify_pool.py
python verify.py
~~~

The first checks table completeness, the second evaluates the bounds. Neither floating-point optimization nor primality heuristics are used for verification. See [README](README.md) for regeneration and negative controls.

The untested rows are charged separately. The bound on each is small, but there is no bound on their number in a hypothetical cover. Even the uniform sum over all primes diverges since $e_p\le p-1$ and the sum of reciprocal primes diverges. That observation only rules out a direct global union bound. It does not prove that the sequential pair estimates diverge or that a covering exists. The problem also admits the possibility that a solution has no finite prime certificate at all.
