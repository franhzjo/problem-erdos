# Supplement to Erdős 322 · Excluding polynomial triples of degree five

**Alternative as of 22 December 2026.** [A rational elimination with two determinants](RESULTANT.md) proves the same lemma independently of the local argument below.

**Frank Luis Villarreal Villón** · 21 December 2026 · Companion to [PROOF.md](PROOF.md)

Written and computationally checked by OpenAI Codex (GPT-6), including a separate adversarial pass. The argument in this supplement is independent of Bombieri–Lang.

**Lemma 4.** Suppose $x,y,z\in\mathbb Q[t]$ have maximum degree five and their cubes sum to a nonzero constant. Then, after permutation, $x+y=0$ and $z$ is constant. In particular there is no such triple attaining three positive values at the same real parameter.

## 1. Two normal forms

By Fermat's theorem for exponent three the leading coefficients at degree five are, up to permutation, $(a,-a,0)$ with $a\ne0$. Write $s=x+y$, $D=x-y$ and $c=x^3+y^3+z^3$. If $s=0$ we are done. Otherwise

$$
s^3+3sD^2+4z^3=4c
$$

gives $10+\deg s=3\deg z$ and $\deg z\le4$. Thus $\deg s=2$ and $\deg z=4$. At a root of $s$, the value of $z$ is a cube root of $c$ in an extension of degree at most two. An irreducible cubic has no such root, so $c$ is a rational cube. Divide the triple by that cube root to make $c=1$, reusing $s,D$ for the scaled polynomials.

Let $H$ be the remainder of $z$ modulo $s$ and put $z=H-3sR$. Then $s\mid1-H^3$ and

$$
D^2=36s^2R^3-36sHR^2+12H^2R+
\frac{4(1-H^3)}{3s}-\frac{s^2}3.
$$

The quadratic $R$ has square leading coefficient over $\mathbb Q$, since its leading coefficient cubed is a nonzero rational square. We use rational affine changes of the parameter. In both cases write $U=t^2+b$ and $B\ne0$.

- **Case A.** If $H$ is constant, $H=1$. Complete the square and rescale to make $R=U$. Write $Q=t^2+pt+d$ and $s=Q/B$. Set $W=BD$, $\lambda=1$ and $J=0$. This includes quadratic $s$ with a double root.
- **Case B.** If $H$ is linear, $s$ is proportional to $H^2+H+1$, since this quadratic is irreducible over $\mathbb Q$ and the remaining factor of $1-H^3$ is linear. Center $R$ and rescale the parameter to make $H=t+q$. Now $R=U/\rho^2$ with $\rho\in\mathbb Q^\times$. Put $Q=H^2+H+1$, $s=\rho^2 Q/B$, $W=\rho BD$, $\lambda=\rho^6$ and $J=1-H$.

Both substitutions give

$$
W^2=Q^2(36U^3-\lambda/3)-36BHQU^2+12B^2H^2U+\tfrac43B^3J.
\tag{8}
$$

## 2. Making the coefficients integral at 7

Work with the extended $7$-adic absolute value on $L=\mathbb Q_7(7^{1/12})$. The extension is totally ramified by Eisenstein's criterion and its residue field is $\mathbb F_7$. Let $M$ be a power of $7^{1/12}$ with $|M|_7\ge1$. Make the substitution $t\mapsto Mt$ and replace $W$ by $W(Mt)/M^5$. Put $h=1/M$. After dividing the old parameters by the factors below we use their original letters for the new ones.

| Case | Parameters in order | Divisors in order | Resulting data in (8) |
|---|---|---|---|
| A | $b,p,d,B$ | $M^2,M,M^2,M^4$ | $H=1$, $Q=t^2+pt+d$, $J=0$, $\lambda=h^6$ |
| B | $b,q,B,\rho$ | $M^2,M,M^3,M$ | $H=t+q$, $Q=H^2+hH+h^2$, $J=h-H$, $\lambda=\rho^6$ |

In both cases $U=t^2+b$. Choose the smallest $|M|_7\ge1$ making all displayed parameters integral. If $|M|_7>1$ at least one is a unit, since all the original valuations are integers and every listed weight divides 12. The resulting $W$ has integral coefficients by multiplicativity of the Gauss norm applied to (8). This argument also applies after each later change of variable whenever the new right side is integral. A bar indicates reduction. We allow finite extensions for lifting roots later.

**First claim.** $\bar B=0$. Suppose otherwise. If $h$ is a unit then $M=1$. We check all reduced polynomials on the right of (8) in $\mathbb F_7[t]$. They are monic of degree ten. In B, $\bar\lambda\in\{0,1\}$ by Fermat's little theorem. The following counts check equality of polynomials, not just equality as functions on the field.

| Case | Tuples tested | Number | Squares | Highest mismatched coefficient, degrees 4, 3, 2, 1, 0 |
|---|---|---:|---:|---|
| A | $(b,p,d,B)$ with $B\ne0$ | 2058 | 0 | 1806, 216, 30, 0, 6 |
| B | $(b,q,B,\lambda)$ with $B\ne0$ and $\lambda=0,1$ | 588 | 0 | 500, 78, 9, 1, 0 |

An explicit finite certificate is [quintic.py](quintic.py). For each tuple compute the right side $f$ using the table with $h=1$. Start $w=t^5$. For $j=4,3,2,1,0$ add $t^j[t^{5+j}](f-w^2)/2$ to $w$. This constructs the sole possible monic square root. Comparing $f$ to $w^2$ gives the mismatch counts. Independently the script tests set membership among all $7^5$ squares of monic quintics. Neither check requires a computer algebra package.

If $\bar h=0$ and $\bar B\ne0$, work in the residue field, omitting bars. In B we have $Q=H^2$ and $J=-H$, so the right side has a simple zero at $H=0$. In A it factors as

$$
U\left((6QU-3B)^2+3B^2\right).
$$

The factors are coprime because the second reduces to $12B^2$ modulo $U$. For a square, the monic $U$ must itself be a square and so must the second factor. If $V^2-(6QU-3B)^2=3B^2$, both factors on the left are constant, contradicting $\deg(QU)=4$. This proves the claim.

Now $36\bar U^3-\bar\lambda/3$ is a square, since $\bar Q$ is monic and $\bar W^2$ is $\bar Q^2$ times this polynomial. If $\bar\lambda\ne0$, its gcd with its derivative has degree at most one, as the derivative is $216t\bar U^2$ and the polynomial is coprime to $\bar U$. A degree-six square would have gcd of degree at least three. Hence $\bar\lambda=0$ and $\bar U=t^2+\bar b$ is itself a square. This forces $\bar b=0$.

## 3. A local obstruction at a simple root

In any integral identity of the shape (8) with $B\ne0$ and $\bar B=\bar\lambda=0$, the reduced $Q$ cannot have a simple root at which $\bar H$ and $\bar U$ are nonzero. Indeed lift that root to an exact root $\alpha$ of $Q$ by Hensel's lemma, extending the residue field and then the local field if needed. At $\alpha$ we have $W/B$ integral by (8). Evaluate (8), its first derivative and its second derivative there, dividing the first equality by $B^2$, the differentiated equality by $B$ and the second derivative by 2. On reduction we get, writing all quantities at the root,

$$
(W/B)^2=12H^2U,\qquad
2(W/B)W'=-36HQ'U^2,\qquad
(W')^2=36(Q')^2U^3.
$$

The square of the middle identity contradicts the other two since $4\cdot12\cdot36-36^2=432$ is nonzero modulo 7. This observation only uses (8) and the stated local conditions, so $U$ may also reduce to a nonzero constant.

## 4. Resolving a double root in A

Here $\bar h=0$ because $\bar\lambda=0$. Minimal scaling forces $p$ or $d$ to be a unit. Hence $\bar Q$ has a nonzero root over the algebraic closure of the residue field. A simple such root contradicts §3 because $\bar U=t^2$. If it is double then $p$ is a unit and $\Delta=p^2/4-d$ is a nonunit.

Choose $r$ with $r^2$ equal to whichever of $\Delta,B$ has larger absolute value, taking either in a tie and extending the field if needed. Substitute $t=rT-p/2$ and divide $W$ by $r^2$. This gives (8) with $Q$ replaced by $T^2-\Delta/r^2$, $B$ by $B/r^2$, and $U$ by $(rT-p/2)^2+b$, now reducing to a nonzero constant $u_0$. At least one of $\Delta/r^2,B/r^2$ is a unit.

If $B/r^2$ is a nonunit, the new $Q$ has simple residual roots and §3 applies. Otherwise write $B_0$ for its nonzero residue. The reduced right side is an even quartic obtained by evaluating

$$
36u_0^3 Y^2-36 B_0 u_0^2 Y+12B_0^2u_0
$$

at $Y=T^2-\overline{\Delta/r^2}$. Its discriminant as a polynomial in $Y$ is $-432B_0^2u_0^4\ne0$. An even quartic square in odd characteristic is the square of a polynomial in $T^2$ by comparison of cubic coefficients. This would force zero discriminant, a contradiction.

## 5. Resolving the coalescing roots in B

If $h$ is a unit, $\bar h=1$ and $H^2+H+1$ has two distinct nonzero roots as a polynomial in $H$ modulo 7. At least one has $t\ne0$, contradicting §3. So $\bar h=0$. Minimality forces $q$ to be a unit since $\bar b=\bar B=\bar\rho=0$.

Take $r$ equal to whichever of $h,B$ has larger absolute value. Substitute $t=rT-q$ and divide $W$ by $r^2$. Put $h'=h/r$ and $B'=B/r$. In (8) the new data are $H=T$, $Q=T^2+h'T+h'^2$, $J=h'-T$, $B'$ in place of $B$ and $U=(rT-q)^2+b$ reducing to $\bar q^2\ne0$.

If $h'$ is a nonunit, $B'$ is a unit and $T=0$ is a simple residual zero of the right side. If $B'$ is a nonunit, $h'$ is a unit and §3 applies to either of the two distinct nonzero residual roots of $Q$.

In the remaining case both are units. Work in the residue field, substitute $T=h'V$ and divide the identity by the square $36h'^4q^6$. With $z_0=B'/(h'q^2)\ne0$ and $P=V^2+V+1$, we would get a square

$$
P^2-z_0VP+z_0^2 V^2/3+z_0^3(1-V)/27.
$$

Its monic square root must be $V^2+(1-z_0/2)V+1+z_0^2/24$. The linear coefficient of the displayed quartic minus the square of this candidate is $z_0^2(z_0-18)/216$, forcing $z_0=18$ in the field. The constant coefficients then differ by $27/4\ne0$ in characteristic seven. This ends case B and proves Lemma 4. $\square$

## Consequence

For the one-root case of [§4 of the main proof](PROOF.md), a positive triple cannot arise in degree five. Outside Mahler's family the only remaining polynomial degrees satisfy $e\ge6$. Equation (6) then gives $O(n^{1/18})$, matching the cost of the dilations in §5.
