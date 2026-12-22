# Erdős 217 · A shift graph with holes in the distance matrix

Frank Luis Villarreal Villón · 22 December 2026 · Research note developed with OpenAI Codex

**Scope.** Given $n$ distinct points in the plane with no three collinear, no four concyclic and at most $n-1$ distinct distances, fix any ordering. Remove $R$ unordered pairs. For each point, the retained distances must strictly increase going away from it on each side separately, even across gaps.

**Theorem.** Under these assumptions $n\le24\sqrt R+10$. Also $R\ge1$ for $n\ge5$. This strengthens [the earlier bound](PROOF.md) $41\sqrt R+13$. It gives a necessary condition for planar crescents. It leaves open which sizes of crescents exist.

## Lemma 1. Cliques of transitions

For **any** $N+1$ points $P_1,\ldots,P_{N+1}$ in the stated general position use the $N$ transitions $P_i\mapsto P_{i+1}$ as vertices. Join $i<j$ when $|P_i-P_j|=|P_{i+1}-P_{j+1}|$. Use all actual distances. Write $B$ for the nonedge count and $s$ for the maximum clique size. Then

$$
s\le N-\lfloor N/4\rfloor,\qquad
B\ge(s-2)(N-s),\qquad
B\ge 3N^2/16-3N/2.
$$

For $N=8$ the argument also gives $B\ge8$.

**Proof.** Three vertices of a clique determine a unique isometry by their congruent noncollinear triangles. Distances to three noncollinear images determine a point, so the whole clique follows that isometry. An outsider with three neighbors in a maximal clique would extend it. Hence the bound on missing cross pairs, also valid trivially if $s\le2$.

Four consecutive transitions in a clique would make five distinct successive iterates of one isometry. A translation would make them collinear, a rotation concyclic. An orientation-reversing isometry squares to a translation or the identity, so points one, three and five would be collinear or repeated. Splitting the transitions into disjoint blocks of four proves the bound on $s$.

In an induced subgraph of $L$ vertices with no four-clique, each edge has at most two common neighbors. There are just two plane isometries mapping its two ordered sources to their images. Each common neighbor follows one of them, and two following the same one would complete a four-clique. Endpoint degrees of an edge thus sum to at most $L+2$. For $e$ edges Cauchy's inequality gives $4e^2\le L\sum_v\deg(v)^2\le L(L+2)e$. The number of nonedges is at least $L^2/4-L$.

For $N=8$, if $s\le3$ apply this last bound. For $s=4,5,6$ the cross bounds are $8,9,8$. The quadratic estimate alone is vacuous here, as was the previous $3N^2/16-2N$.

For the general quadratic bound take $N\ge9$, smaller cases being automatic. When $s\ge N/4$, concavity gives the minimum of $(s-2)(N-s)$ over $[N/4,3N/4+3/4]$ at an endpoint. The values are $3N^2/16-3N/2$ and $3N^2/16-7N/8+15/16$. Otherwise repeatedly remove a maximum clique of size $u\ge4$ until the remaining $L$ vertices have no four-clique. Each removal misses at least $u/2$ pairs per remaining vertex, since $u-2\ge u/2$. Summing over the removed blocks and the remainder gives

$$
B\ge (N^2-L^2-\sum u^2)/4+L^2/4-L\ge3N^2/16-N,
$$

because every $u<N/4$. This proves the lemma and implies the previous graph estimate.

### Worked example with N = 8

In order take

$$
(0,0),(1,1),(2,0),(3,1),(2,6),(3,-5),(4,6),(5,-5),(8,4).
$$

The glide reflection $(x,y)\mapsto(x+1,1-y)$ realizes $S=\{1,2,3,5,6,7\}$. Hence its 15 internal pairs pass. For each outsider, the entries below compare squared distances before and after shifting both indices.

| outsider vs. | 1 | 2 | 3 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 10→26 | 4→36 | 2→26 | 26→122 | 36→4 | 26→130 |
| 8 | 50→58 | 52→52 | 34→34 | 130→106 | 4→20 | 122→90 |

The pair $(4,8)$ gives $40\to 40$. Thus $s=6$ and $B=6+4=10$ out of 28 comparisons. The minimum absolute area determinant is 2 and the minimum absolute circle determinant is 8. [The integer check](shift_example.py) also checks all 84 triples and 126 quadruples for general position. This is an example for the graph lemma only. It has 16 distinct distances.

## Lemma 2. Anchored variation

Take an anchor followed by a subsequence $P_1,\ldots,P_M$ with all anchor pairs retained. Put $N=M-1$, $t=n-M-1$. Suppose $d_j^-\le b$, where $d_j^-$ counts deletions to the left within this subsequence. Define $d_i^+$ to the right similarly. If the subsequence has at most $r$ deleted pairs, its shift graph satisfies

$$
B\le N(2t+b)+6r.
$$

**Proof.** For retained $i<j$ let $h(i,j)$ equal the rank of the distance in the full increasing list of distinct distances, starting at 1, minus $j-i$. The anchor distance to $P_j$ has rank at most $n-1-(M-j)=j+t$. From $P_j$, the anchor and the retained points before $P_i$ supply at least $i-d_j^-$ larger distances. Thus $h(i,j)\le t+d_j^-$.

In a fixed row move right, or in a fixed column move left. If the first retained pair has span $g_0+1$, its $h$ is at least $-g_0$. A later step across $g$ holes raises rank by at least 1 and span by $g+1$, so $h$ drops by at most $g$. For instance ranks $4,5$ at spans $3,5$ give $h=1,0$, a drop paid by the single hole. The initial holes and the later gaps are disjoint. Since upward variation equals last value minus first plus downward variation, the row total is at most $t+b+d_i^+$ and the column total at most $t+2d_j^-$. Empty lists contribute zero.

At most $3r$ comparisons involve a missing member of $(i,j),(i,j+1),(i+1,j+1)$, since a deletion can play each role once. Otherwise both steps from the outer two listed pairs to the middle pair are gapless and outward, so $h$ cannot decrease. A nonedge means the starting ranks differ at the same span. At least one step increases $h$ by one or more. Each directed step belongs to at most one such comparison. Add the variations in $N$ rows and $N$ columns, using $\sum d_i^+=\sum d_j^-\le r$. This proves the bound.

## Choosing the anchor and proving the theorem

With no deletions any index interval lies on a nested chain of all spans $1,\ldots,n-1$. Strict increase and the distance budget force rank to equal span. All shifts preserve distance, contradicting Lemma 1 for $n\ge5$.

Let $x=\sqrt R\ge1$, assume $n>24x+10$ and take $b=\lfloor x\rfloor$. First discard the $y$ points with more than $b$ missing pairs to their left in the original ordering. These charge disjoint pairs by right endpoint. If $r$ deletions remain, then $r+xy\le R$. In particular $y\le x$.

Among the remaining points choose an anchor minimizing $p$, the number of earlier remaining points plus its number of missing pairs to later remaining points. The first $p$ candidates must have at least $p,p-1,\ldots,1$ such missing pairs respectively. These pairs have distinct left-endpoint assignments, so $p(p+1)/2\le r$. Here $p$ is at most the number remaining minus one. Use all retained neighbors to the right of this anchor as the subsequence. Writing $z=\sqrt r/x$ gives

$$
t=y+p\le x(1-z^2+\sqrt2 z)\le 3x/2,\qquad N=n-t-2>(45/2)x+8.
$$

Now Lemma 1 gives $B/N>135x/32$. Lemma 2 gives

$$
B/N\le 2t+b+6r/N
\le x(3+2\sqrt2 z-26z^2/15)
\le (54/13)x<(135/32)x.
$$

The penultimate inequality is completion of the square. This contradiction proves the theorem. No computation is needed.

## Comparison with the December notes

Yi Yu's [1 December abstract](https://aixiv.online/abs/2612.01054) ([Zenodo 24732329](https://doi.org/10.5281/zenodo.24732329)) compares the outer side with both inner sides of every ordered triple. The [2 December abstract](https://aixiv.online/abs/2612.01557) ([Zenodo 24755243](https://doi.org/10.5281/zenodo.24755243)) uses strict one-step interval extension. These conditions are equivalent without holes by iteration. Both abstracts give at least $m+\lfloor(m-5)/8\rfloor$ distinct distances for $m\ge5$. We compare their stated conclusions only. Neither note is needed in our proof.

For example, taking that bound as given, delete a chosen endpoint of each missing pair and keep the other points. The resulting $m\ge n-R$ points are exactly ordered. For $m\ge5$ one gets $8(n-m)\ge m-4$, hence $9R\ge n-4$, also immediate for $m<5$. This linear consequence can be stronger for small sizes. Our theorem gives $R\ge (n-10)^2/576$ for $n>10$ while allowing arbitrary missing pairs. Neither argument supplies an ordering with few holes.

The estimates are proposed for external review. No claim of human verification or priority is made.
