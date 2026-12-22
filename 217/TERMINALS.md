# Erdős 217 · Counting final entries instead of choosing an anchor

Frank Luis Villarreal Villón · 22 December 2026 · Partial result developed with OpenAI Codex

**Theorem.** Let $n$ distinct planar points have no three collinear, no four concyclic and at most $n-1$ distinct distances. Choose any ordering and delete $R$ unordered pairs. Suppose that on each side of each point the retained distances strictly increase outwards, including across gaps. For $n\ge5$ we have $R\ge1$ and

$$
n\le20\sqrt R+3.
$$

This note uses only [Lemma 1](CLIQUE.md) (illustrated there with eight transitions) for the graph estimate. The [anchored proof](CLIQUE.md) provides an independent variation argument giving $24\sqrt R+10$. The original [note](PROOF.md) gave $41\sqrt R+13$. All three estimates are necessary conditions. None assumes that a large crescent admits an order with few deletions.

**Proof.** For $R=0$, a nested chain of intervals of successive lengths through any given pair forces its distance rank to equal its span, as the ranks are between 1 and $n-1$. All consecutive shifts preserve distance. By Lemma 1 this is impossible for $n\ge5$.

Suppose $x=\sqrt R\ge1$ and $n>20x+3$. Set $N=n-1$. On the whole order, write $d_i^+$ and $d_j^-$ for the number of holes in row $i$ and column $j$ of the strictly upper triangular distance matrix. Each sum of these counts is $R$. For a retained pair $i<j$ set $h(i,j)$ equal to its rank among all distinct distances, starting at 1, minus $j-i$. At $j$ the retained points before $i$ give at least $i-1-d_j^-$ greater distances, whence

$$
h(i,j)\le n-j+d_j^-.
$$

Let $B$ count all unequal shift comparisons of actual distances, even those involving deletions. Call a comparison of $(i,j)$ with $(i+1,j+1)$ clean if both pairs and $(i,j+1)$ are retained. On the two outward steps to $(i,j+1)$, one in a row and one in a column, $h$ cannot decrease. A failed clean comparison forces a positive integer increase on at least one step, since the two starting spans are equal. Each directed step appears at most once. There are at most $3R$ comparisons that are not clean.

### A row ending at a chosen entry

In row $i$, choose any retained entry $j$ as a terminal and let $k$ be the number of retained entries strictly after it. Count only outward steps between consecutive indices of the original order that strictly increase $h$. Their number on the entire row is at most

$$
2k+d_j^-+d_i^+ . \tag{1}
$$

Indeed let $e=n-j-k$ count holes after $j$. Up to $j$, the first value of $h$ is at least minus the number of initial holes. Across any later gap of $g$ holes, rank rises by at least 1 and span by $g+1$, so a drop is at most $g$. Since these sets of holes are disjoint, upward variation through $j$ is at most $h(i,j)+d_i^+-e$. After $j$ there are at most $k$ possible retained destinations. Substituting the bound for $h(i,j)$ proves (1).

### Paying for both ends

Define
$$
q=\min_j\{2(n-j)+d_j^-\},\qquad
p=\min_i\{2(i-1)+d_i^+\}.
$$

Let $a$ be the nearest integer to $x/\sqrt3$, so $1\le a\le n$. Put $C=R/a+3a-2$. The first $a$ rows contain at least $ap-a(a-1)$ holes and the last $a$ columns at least $aq-a(a-1)$. The overlap has at most $a^2$ entries. Thus

$$
p+q\le C=2\sqrt3 x+3(a-x/\sqrt3)^2/a-2\le 2\sqrt3 x-5/4.
$$

### Common terminal and exceptional rows

Choose a minimizing $j_*$ for $q$. Every row $i<j_*$ retaining $j_*$ costs at most $q+d_i^+$ steps by (1), as $k\le n-j_*$. Rows $i\ge j_*$ have at most $n-j_*$ steps. At most $d_{j_*}^-\le q$ rows miss the terminal.

Every exceptional row costs at most $C-p+d_i^+$. To see this, take its last $a$ retained entries, indexed backwards by $k=0,\ldots,a-1$. Their $a$ columns contain at most $R-ap+a(a-1)+a^2$ holes by subtracting the first $a$ rows and allowing for the overlap. Averaging therefore gives a terminal with

$$
2k+d_j^- \le (a-1)+R/a-p+(a-1)+a=C-p.
$$

Now use (1). If fewer than $a$ entries are retained, the row costs at most $a-1$, which suffices since $p\le R/a+a-1$ by counting the first $a$ rows alone.

Write $P=p+q$. All row costs together are at most $Nq+R+q(C-P)$. Reversing indices sends $(i,j)$ to $(n+1-j,n+1-i)$, preserves $h$ and swaps $p,q$. Thus column costs are at most $Np+R+p(C-P)$. Since $N>P$ and $C\ge P$, including the $3R$ possibly unclean comparisons gives

$$
B\le NP+5R+P(C-P)\le NC+5R.
$$

But [Lemma 1](CLIQUE.md) and $N>20x+2$ imply

$$
B/N\ge3N/16-3/2>(15/4)x-9/8,
\qquad B/N\le C+5R/N<(2\sqrt3+1/4)x-5/4.
$$

These inequalities are incompatible. This proves the theorem.

**Attribution.** The terminal argument and the use of the last $a$ retained entries arose in adversarial AI reviews. The theorem remains a partial result for external scrutiny. It does not determine the admissible cardinalities of crescent configurations.
