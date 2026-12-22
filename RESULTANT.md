# Erdős 322 · A rational proof of the quintic exclusion

Frank Luis Villarreal Villón · 22 December 2026 · Partial result developed with OpenAI Codex

This alternative proof of [Lemma 4](QUINTIC.md) ends with two polynomial determinants over the integers. It uses coefficient comparison and exact interpolation. See the [exact certificate](resultant.py). Section 4 separates its role in the cubic counting argument from the conjectural input.

## 1. Reduction to a square

**Lemma 4.** Let three rational polynomials with $\max(\deg x,\deg y,\deg z)=5$ have cubes summing to a nonzero constant $c$. After a permutation two sum to zero and the third is constant.

By Fermat's theorem for exponent three, the degree-five coefficients are $a,-a,0$ up to permutation. Put $s=x+y$, $D=x-y$. If $s=0$ the conclusion follows. Otherwise $s^3+3sD^2+4z^3=4c$ forces $10+\deg s=3\deg z$ and $\deg z\le4$, hence $\deg s=2$ and $\deg z=4$. Evaluating at a root of $s$ shows that $T^3-c$ has a root in an extension of degree at most two. It is reducible and has a rational root. Divide all three polynomials by that root and reuse the letters, so $c=1$.

Write $z=H-3sR$ with $\deg H\le1$. Then $s\mid 1-H^3$ and

$$
D^2=36s^2R^3-36sHR^2+12H^2R+4(1-H^3)/(3s)-s^2/3.
$$

The quadratic $R$ has square leading coefficient by comparing leading terms. Translate to center $R$ and rescale the variable as follows, writing $U=t^2+b$, $Q=t^2+pt+d$.

- **A.** For constant $H$ one has $H=1$. Make $R=U$ and write $s=Q/B$, $W=BD$, $\lambda=1$, $J=0$.
- **B.** Otherwise $s$ is proportional to the irreducible quadratic $H^2+H+1$ by the divisibility above. Make $H=t+q$, so $R=U/\rho^2$ for rational $\rho\ne0$. Take $Q=H^2+H+1$, $s=\rho^2 Q/B$, $W=\rho BD$, $\lambda=\rho^6$, $J=1-H$.

In both cases $B\ne0$ and

$$
W^2=36Q^2U^3-(\lambda/3)Q^2-36BHQU^2+12B^2H^2U+(4/3)B^3J.
$$

## 2. Coefficients at infinity

Set $w=1/t$, $C=1+pw+dw^2$, $V=1+bw^2$, $H_*=wH(1/w)$ and $J_*=wJ(1/w)$. Choose the sign of $W$ with leading coefficient 6. Matching down from degree ten forces $8w^5W(1/w)$ to be the truncation through degree five of

$$
C(48+72bw^2+18b^2w^4)-12Bw^3 H_*(2+bw^2).
$$

Call that truncation $Z$. Indeed squaring matches through degree five in $w$, and its constant term 48 uniquely determines each next coefficient. Define

$$
E=6912C^2 V^3-6912Bw^3H_*CV^2+2304B^2w^6 H_*^2V+256B^3w^9 J_*-3Z^2.
$$

We must have $E=64\lambda w^6 C^2$. Write $L_6=[w^6]E=64\lambda\ne0$ and $G_j=[w^j](E-L_6 w^6 C^2)$. All $G_j$ must vanish.

**Case A.** Expansion gives $L_6=864b(-b^2+6db-4B)$ and $G_7=1728pb(2B-3db)$. Hence $b\ne0$. If $p\ne0$ then $2B=3db$. After this substitution,

$$
G_9/216=p(6db^3-9b^4),\qquad G_8/36=36db^3+36d^2b^2-27b^4.
$$

The first forces $d=3b/2$, making the second $108b^4\ne0$.

Thus $p=0$. Put $q=d/b$, $r=B/b^2$. The equations $G_8/(36b^4)=G_{10}/(36b^5)=0$ become

$$
-144q^2+96qr+216q+16r^2-120r-27=0,
$$

$$
-144q^3+96q^2r+216q^2-192qr+64r^2=0.
$$

The determinant eliminating $r$ is $331776A(q)$ with

$$
A(q)=16q^6-128q^5+304q^4-312q^3+144q^2-24q+9.
$$

Its polynomial factor $A$ has values $2,2,1,2,4,2,6$ modulo 7 at $0,\ldots,6$. Any rational root would have denominator dividing 16, hence would reduce to a root modulo 7. This is impossible.

**Case B.** Here $p=2q+1$, $d=q^2+q+1$. At $b=0$, $G_7=-1152(q+1)B^2$ forces $q=-1$, where $G_8=-1152B^2\ne0$. Thus set $r=B/b\ne0$. Substituting $B=br$ gives $G_7=288b^2(3rb-L)$ with

$$
L=18(2q+1)(q^2+q+1)-12q(2q+1)r+4(q+1)r^2.
$$

Define $f,g$ by substituting $B=br$, dividing $G_8,G_9$ by $432b^2,96b^2$ respectively, then setting $b=L/(3r)$ and multiplying both by $(3r)^2$. These are polynomials because after the first division the degree in $b$ is at most two. Their degrees in $r$ are 5 and 6. The determinant eliminating $r$ is

$$
-2^{19}3^{34}(q+1)(2q+1)^6(q^2+q+1)^8 K(q)D_8(q)
$$

where

$$
K(q)=q^4+4q^3+4q^2-3q+3,
$$

$$
D_8(q)=q^8-20q^7+22q^6+247q^5+505q^4+682q^3+535q^2+190q+25.
$$

The monic $K$ has no root among $\pm1,\pm3$. The monic $D_8$ takes values $4,3,3,2,4,1,3$ modulo 7. The quadratic has negative discriminant. At $q=-1,-1/2$ the respective monic gcds of $f,g$ in $\mathbb Q[r]$ are $1,r^2$, both excluding $r\ne0$. This finishes the proof.

## 3. Checking the determinant identities

For polynomials $f,g$ of degrees $m,n$ in $r$ take the $n$ coefficient rows of $r^i f$ for $0\le i<n$, followed by the $m$ rows of $r^i g$ for $0\le i<m$, in ascending powers. A common root annihilates every row against $(1,r,\ldots,r^{m+n-1})$, so the determinant vanishes even when a leading coefficient specializes to zero.

[Run the certificate](resultant.py) with standard Python 3.10 or later using `python resultant.py`. It constructs $E$ by integer polynomial multiplication and checks the coefficients and the two special gcds. To verify the factorizations it uses the following exact interpolation argument. In either input of $r$-degree $k$, the coefficient at $r^j$ has $q$-degree at most $k+1-j$, checked term by term. In a determinant product the sum of the selected $j$ equals the sum of column indices minus the row shifts, hence $mn$. The degree in $q$ is at most $mn+m+n$, also checked on the factored side. For $(m,n)=(2,2),(5,6)$, equality at respectively 9 and 42 distinct integers therefore proves the identities over $\mathbb Q$. This is a finite proof of polynomial identities, independent of sampling levels of the counting problem.

## 4. Where the geometry enters the count

The following gives a route through [§§4–5 of the main note](PROOF.md) for checking the hypotheses separately. Write $F=x^3+y^3+z^3$. A positive triple of level $n$ is determined by its projective direction, of height at most $n^{1/3}$.

1. **Fixed exceptional directions, unconditional.** A fixed proper closed subset of the projective plane consists of finitely many points and curves over the algebraic closure. Singular points and intersections of distinct conjugates account for only finitely many directions. The remaining rational points lift uniquely to the normalization of a fixed geometrically integral curve over $\mathbb Q$. For genus at least two use Faltings. In genus one a rational point supplies an origin. For the ample pullback $L$ of a line, take $a$ large enough that $aL-2[O]$ has positive degree. Its logarithmic height is bounded below, so the canonical height is $O(1+\log n)$ by the height comparison for $2[O]$. Mordell–Weil and its positive definite height pairing bound the count by a power of $1+\log n$. These are standard theorems on fixed curves. No uniform bound over varying curves is needed.
2. **Genus zero.** With a rational point, use coprime parameters $u,v$ and base-point-free integral binary forms $f_i$ of degree $e$. The two affine Bézout identities in the main proof give a fixed $D_0$ and $D_0(x,y,z)=a(f_i(u,v))$ for an integer $a\ne0$. Thus $a^3G(u,v)=D_0^3 n$ with $G=F(f_i)$. If $G$ has at least two distinct projective roots, two independent linear factors in a fixed splitting field have a divisor bound on their ideals and a polylogarithmic bound on generators as detailed in §4. This gives $O_\epsilon(n^\epsilon)$. If $G$ is zero there are no triples.
3. **One projective root.** Its uniqueness makes it rational. Move it to infinity, so $G=cv^{3e}$ and $av^e=D_0(n/c)^{1/3}=N$ with the signs chosen positive. The parameters satisfy $|u|\ll v$ by the height lower bound on the forms. Summing over $v^e\mid N$ gives $O(\sum_{v^e\mid N}\varphi(v))=O(n^{1/(3e)})$. The polynomials $f_i(T,1)$ have maximum degree exactly $e$ because the forms have no common zero at infinity. Degrees at most four contribute only the already counted Mahler family by Lemma 3. The proof above excludes five. All other contributions are $O(n^{1/18})$.
4. **Passage to all directions, conditional.** [Davidson and Wooley, §3 and Lemma 4.1, p. 9](https://hexagonmath.org/pdf/2612.01182v2) allow $k=3,d=12$ and coefficients $(1,1,1)$. Under weak Bombieri–Lang over $\mathbb Q$ they give a single nonzero polynomial $H$ independent of the level and a bound $O(P^{2/12})$ off its zero set in a box of radius $P$. For any nonzero homogeneous component $H_j$, if $H_j(v)\ne0$, at least one $H(iv)$ with $1\le i\le\deg H+1$ is nonzero. Apply the estimate at level $i^3 n$ and radius $i n^{1/3}$ to these injective dilations. The sum is $O(n^{1/18})$. The remaining directions satisfy the fixed projective equation $H_j=0$ and are covered by steps 1–3.

The family count, the fixed-locus bound and the quintic exclusion are unconditional. The uniform estimate over all directions and the corresponding maximum in Theorem 2 retain the hypothesis. An audit of the advertised proof of Bombieri–Lang lies outside this note.
