# Erdős 203 · One joint lift and the cost of a subfamily

Frank Luis Villarreal Villón · 22 December 2026 · Partial result developed with OpenAI Codex

**Yes.** The proposed 6,550 replaces [Nguyễn Tuấn Ngọc's 1,200](https://github.com/tuanngocfun/open_solving/blob/3696c5e1078f78bc57ed55fb153dae42257d4e50/erdos-203/combined-screen/notes/MOD36_CARDINALITY1200.md) for the **same class**. A finite list of distinct primes $p>3$ must cover all $k,\ell\ge0$, using at most one condition $2^k3^\ell=t_p\bmod p$ per prime. Both bounds allow arbitrary orders. Hybrid factorizations and the unrestricted existence problem remain outside this conclusion.

## Lemma 1. Joint lift

Pick $(k,\ell)$ uniformly modulo $\operatorname{lcm}(36,s,t)$, conditioned on its reduction modulo 36 lying in a nonempty set $M$. Require two equations $ak+b\ell=u\bmod s$ and $ck+d\ell=v\bmod t$, with $\gcd(a,b,s)=\gcd(c,d,t)=1$. Write $g=\gcd(s,36)$, $g'=\gcd(t,36)$ and $m(u,v)$ for the number of points in $M$ satisfying the equations **reduced** modulo $g,g'$.

If $s,t$ have only 2 and 3 as possible prime factors and neither $8$ nor $27$ divides $\gcd(s,t)$, the probability of both equations is exactly

$$
\frac{m(u,v)}{|M|}\frac{gg'}{st}.
$$

In all cases an upper bound is

$$
\frac{1296}{|M|}\frac{\gcd(s,t,ad-bc)}{st}.
$$

**Proof.** For 2 and 3 separately, at most one equation needs digits above those seen modulo 36. At each further digit a unit coefficient fixes one new digit after the other has been chosen freely. The fractions multiply to $(g/s)(g'/t)$. For the universal bound drop the mask from the numerator and divide by its probability $|M|/1296$. To count the unrestricted intersection at a prime $h$, let the exponents in $s,t$ be $A\ge B$ after swapping rows if necessary. If $A>0$, solve the first equation using a unit coefficient, say $a$. It costs $h^{-A}$. Substitution in the second leaves $(ad-bc)\ell=av-cu\bmod h^B$, of probability at most $\gcd(h^B,ad-bc)/h^B$. Multiply over primes. This argument needs no independence between the two equations.

For the actual sampling law, each earlier prime $h\ge5$ has conditional density bounded by $C_h$ times uniform. Integrate the last constrained coordinate first, bounding its **intersection** by the uniform fraction just computed times $C_h$. Unconstrained coordinates integrate to 1. Repeat backwards, paying each participating $C_h$ once. With $s,t$ now the full earlier moduli, this gives exactly the bound in [§4](PROOF.md) since the common determinant factor at 2 and 3 is already visible in the first case.

## A hand check with primes 5, 7, 13, 19, 67 and 89

Exclude the target 1 for each of the first four primes. Equivalently exclude zeros of $k+3\ell\bmod4$, $4k+5\ell\bmod6$, $k+4\ell\bmod12$ and $k+13\ell\bmod18$. The counts by $k\bmod4$ (rows) and $\ell\bmod4$ (columns) sum to 714.

| | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 0 | 0 | 54 | 36 | 54 |
| 1 | 54 | 0 | 54 | 72 |
| 2 | 48 | 81 | 0 | 81 |
| 3 | 54 | 72 | 54 | 0 |

To reproduce the table, discard diagonal cells. In every other cell start with 81 choices modulo 9. Exclude $k=\ell\bmod3$ if $\ell$ is even, $k=-\ell\bmod3$ if $4\mid k$, and $k=-4\ell\bmod9$ if $k+\ell$ is even. Count a union when tests overlap.

Use targets 2 and 3 at 67 and 89 respectively. The joint orders are 66 and 88. For 67 the powers of 2 at exponents 33, 22, 6 are 66, 37, 64. For 89 the powers of 3 at 44 and 8 are 88 and 64. Before choosing the common prime coordinate 11, raise the two target equations to the eleventh power.

- Modulo 67, $(2^{11},3^{11})=(38,66)$ with $38^3=-1$ and 38 of order 6. This requires $k+3\ell=1\bmod6$.
- Modulo 89 the pair is $(1,37)$ with 37 of order 8. This requires $\ell=1\bmod8$.

The visible tests give $\ell=1\bmod4$ and $k=1\bmod3$ with $k$ even. There are $9\cdot6=54$ possibilities. Only prime 13 intervenes, removing $3\cdot3=9$ with $4\mid k$ and $\ell=2\bmod3$. **45 survive.** For this fixed mask, 45 is the maximum over the targets at 67 and 89. For odd $\ell$, even $k$ always loses 9 to prime 13, while odd $k$ loses a whole diagonal cell of 27. For even $\ell$ the test at 7 alone removes 18 of 54. Exactly half of the lifts of the 45 points have $\ell=1\bmod8$. The joint activation probability is therefore $45/(2\cdot714)=15/476$. Equivalently, the visible amplification is $24\cdot45/714$ and the unrestricted probability is $1/48$.

## Lemma 2. Charging a subfamily

For a fixed mask let $a_i\ge0$ be the table's individual costs and $U_{ij}\ge0$ its unordered pair costs, taking missing terms as zero. Put $z_i=a_i+\tfrac12\sum_{j\ne i}U_{ij}$. For any set $S$ of present tested rows,

$$
\sum_{i\in S}z_i-\left(\sum_{i\in S}a_i+\sum_{\{i,j\}\subseteq S}U_{ij}\right)
=\tfrac12\sum_{i\in S,\ j\notin S}U_{ij}\ge0.
$$

For the example, $q=11$, $r=4$, both weights are 1, so the exact pair allowance before upward rounding is $(15/476)/[(2r-1)(q-r)]=15/23324$. Each endpoint receives $15/46648$. With one present the true pair term vanishes and the remaining half is harmless. A group with just two active rows can even be avoided entirely.

Use the sampling law built **for S**. The bounds above and [§3](PROOF.md) hold for every such law, with the same numerical table. If a whole group has size at most its budget, each subfamily also costs zero there. With $K-|S|$ untested rows, each costing at most $1/26000$, covering forces

$$
1\le \sum_{i\in S}z_i+(K-|S|)/26000
\le K/26000+\sum_{\text{all tested } i}(z_i-1/26000)_+.
$$

The [small check](lift_example.py) enumerates exponents directly. The full 6,550 uses [both certificate scripts](README.md) and all [twelve masks](certificate.txt). The six primes above illustrate one step only.
