# Pair deletions in planar crescent configurations

**22 December 2026.** See [Lemma 1, the N = 8 example and the anchored estimate](CLIQUE.md), then the [stronger terminal proof](TERMINALS.md) giving $n\le20\sqrt R+3$ for $n\ge5$. The following text preserves the earlier argument.

**Frank Luis Villarreal Villón · 21 December 2026 · Partial result for review**

This AI-assisted research note concerns [Erdős problem 217](https://www.erdosproblems.com/217). Which positive integers $n$ admit $n$ planar points, no three collinear and no four concyclic, with exactly $n-1$ distances of multiplicities $1,\ldots,n-1$ in some order?

## Statement

Fix any linear ordering of the points. Delete some unordered pairs, keeping all points. At each point require that the retained distances on its left increase strictly as one moves left, and those on its right increase strictly as one moves right. Distances across a gap are still compared. There is no comparison between the two sides.

**Theorem.** For any $n$ planar points in the stated general position with at most $n-1$ distinct distances, in every ordering, any such deletion of $R$ pairs satisfies

$$
n\le 41\sqrt R+13.
$$

Moreover $R\ge1$ for $n\ge5$. In particular every planar crescent of size $n\ge5$ requires at least

$$
\max\{1,\lceil (\max(0,n-13))^2/1681\rceil\}
$$

deletions in every ordering. At least that many triples violate the strict outer-distance condition, since deleting the outer pair of every violating triple suffices.

For exact monotonicity, Yi Yu reports a stronger distance count of $n+\lfloor(n-5)/8\rfloor$ for $n\ge5$ ([aiXiv 2612.01054](https://aixiv.online/abs/2612.01054), [2612.01557](https://aixiv.online/abs/2612.01557)). The result here concerns arbitrary holes in the distance matrix. Removing endpoints of bad pairs and applying an exact-order theorem alone would only yield a linear deletion requirement. Our proof is self-contained and uses no multiplicity hypothesis. For the earlier nine-point exclusion see [Yifei Wang](https://arxiv.org/abs/2611.03688). We do not decide existence for ten or more points.

## 1. A graph of consecutive shifts

On any ordered subsequence $P_1,\ldots,P_{N+1}$ form a graph on $1,\ldots,N$ by joining $i,j$ if

$$
|P_i-P_j|=|P_{i+1}-P_{j+1}|.
$$

Use the actual distances even for deleted pairs. Write $B$ for the number of nonedges. We claim

$$
B\ge 3N^2/16-2N. \tag{1}
$$

A clique of at least three vertices is realized by a single plane isometry taking $P_i$ to $P_{i+1}$ on that clique. Congruent noncollinear triangles determine it, and distances to three noncollinear points determine every additional image. A maximal clique of this size therefore has at most two neighbors in it from each outside vertex. Indeed, three neighbors would force that same image rule at the outside vertex, extending the clique.

Four consecutive indices cannot belong to a clique. Otherwise five distinct points would be successive iterates of an isometry. A translation gives collinearity and a rotation gives concyclicity. For an orientation-reversing isometry its square is a translation or the identity, so the first, third and fifth points are collinear or repeat. Thus the largest clique size $s$ satisfies $s\le N-\lfloor N/4\rfloor$.

We need only consider $N\ge11$, since otherwise (1) is trivial. If $s\ge N/4$, then $B\ge(s-2)(N-s)$. By concavity the minimum over $[N/4,3N/4+3/4]$ is at an endpoint. Both endpoint values are at least the right side of (1).

Otherwise repeatedly remove a maximum clique of size $u\ge4$ until the remaining $L$ vertices have clique number at most three. Each removal contributes at least $(u-2)$ times the number of vertices left after that removal in missing cross pairs, hence at least $u/2$ times that number. In the residual graph each edge has at most two common neighbors. There are two plane isometries taking the ordered pair of sources to the ordered pair of images. Each common neighbor must follow one of them. Two following the same one would give a four-clique. Consequently the endpoint degrees of an edge sum to at most $L+2$. With $e$ residual edges, summing and applying Cauchy gives $4e^2\le L\sum_v\deg(v)^2\le L(L+2)e$, so $e\le L(L+2)/4$. Including the residual nonedges gives

$$
B\ge (N^2-L^2-\sum u^2)/4+L^2/4-L
\ge 3N^2/16-N,
$$

since each removed size is less than $N/4$. This proves (1).

## 2. An anchor and ranks with holes

When $R=0$, every interval $[i,j]$ can be nested inside a full chain from a two-point interval to $[1,n]$ with one endpoint extended at each step, passing through $[i,j]$. The $n-1$ distances on the chain strictly increase. Hence every pair has distance rank $j-i$ in the sorted list of distinct distances, starting at 1. The shift graph is complete, impossible for $n\ge5$.

Suppose now $x=\sqrt R\ge1$ and, for a contradiction, $n>41x+13$. Put $k=\lceil x\rceil$ and $b=\lfloor\sqrt2 x\rfloor$. Among the first $k$ vertices choose an anchor with at most $R/k$ deleted pairs to its right, by averaging. Keep its later neighbors with retained anchor pair, omitting also vertices with more than $b$ deleted pairs to their left in the original ordering. There are at most $R/(b+1)$ vertices of this latter kind. Relabel the remaining subsequence $P_1,\ldots,P_M$ in order, excluding the anchor. Write $N=M-1$, $t=n-M-1$. Then

$$
M\ge n-k-R/k-R/(b+1),\qquad
t\le(2+1/\sqrt2)x,\qquad N>38x+11.
$$

Let $d_i^+,d_i^-$ count deleted pairs within the subsequence towards the right and left, respectively. Each of their two sums is at most $R$, and $d_i^-\le b$. For a retained pair $i<j$ put

$$
h(i,j)=\operatorname{rank}(|P_i-P_j|)-(j-i)
$$

using ranks among all original distances. We have

$$
\max(-d_i^+,-d_j^-)\le h(i,j)\le t+d_j^- . \tag{2}
$$

For the lower bounds count retained pairs strictly inside the interval incident to either fixed endpoint. For the upper bound, the distance from the anchor to $P_j$ has rank at most $n-1-(M-j)=j+t$ by comparison with later anchor distances. At $P_j$ at least $i-d_j^-$ greater retained distances are provided by the anchor and the earlier points before $P_i$. This proves (2).

## 3. Variation and the cost of gaps

Read a row with left endpoint fixed towards the right, or a column with right endpoint fixed towards the left. Along either retained list an outward step over $g$ deleted entries increases rank by at least one while increasing interval length by $g+1$. Hence $h$ can decrease by at most $g$. Total downward variation is bounded by the number of deletions on that side. Upward variation is at most the range plus downward variation, also for lists of length at most one.

By (2) the total upward variation in row $i$ is at most $t+b+2d_i^+$, and that in column $j$ is at most $t+3d_j^-$. For a shift comparison $1\le i<j\le N$, if any of $(i,j),(i,j+1),(i+1,j+1)$ is deleted, charge the comparison to a deletion. There are at most $3R$ such comparisons.

Otherwise both outward steps to $(i,j+1)$ are gapless, and $h$ cannot decrease on them. If the comparison is a nonedge then the two starting ranks differ, so at least one step has an integer increase of at least one in $h$. A given oriented step belongs to at most one comparison. Summing rows $1,\ldots,N$ and columns $2,\ldots,M$ yields

$$
B\le 3R+N(2t+b)+5R
\le 8x^2+(4+2\sqrt2)Nx.
$$

Dividing (1) and this last inequality by $N$ contradicts

$$
3N/16-2> (57/8)x >
(4+2\sqrt2+8/38)x > (4+2\sqrt2)x+8x^2/N.
$$

This completes the proof. The computation in this repository illustrates the deletion problem and is not used in the proof.

## Scope and disclosure

The obstruction is uniform over all orderings. It does not force an ordering with few deletions. That missing implication prevents a general nonexistence conclusion. OpenAI Codex developed and wrote this argument at the request of Frank Luis Villarreal Villón. Internal AI review does not establish priority or replace human review.
