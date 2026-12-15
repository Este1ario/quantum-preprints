# Affine slices of the binary cube, Dicke-state fidelity and the sharp Fourier weight of quadratic phases

*Research manuscript · Version 1.0 · 16 December 2026*

## Abstract

An affine space of dimension $h$ over $\mathbb F_2$ contains at most $\binom{h+1}{k}$ words of weight $k$ whenever $h\ge2k-1$. The dimension threshold is best possible for every $k\ge2$. We prove an exact middle-layer estimate by partitioning coordinates into independent sets, bounding the weight enumerator of the dual space and integrating its characteristic function. A separate argument removes zero coordinates while keeping track of the change of dimension. The resulting bounds determine the stabilizer fidelity of every qubit Dicke state and the largest absolute Fourier weight on each level of a quadratic Boolean phase, both for a fixed number of variables and with the number of variables free. The optimal uniform coefficient of $(1+\sqrt2)^k/\sqrt{k}$ in the latter problem is $2^{1/4}/\sqrt\pi$. This retains the numerical upper bound of Becker, Slote, Volberg and Zhang while correcting the sharpness claim and an unrestricted affine counting lemma. We also obtain the large-dimension formula for constant-weight words in binary linear codes, with a necessary full-space boundary case.

## 1. Main results and prior work

Let $W$ be a nonempty affine subspace of $\mathbb F_2^n$ of dimension $h$. Write

$$
 N_k(W)=|\{x\in W:|x|=k\}|,\qquad
 p_k(W)=2^{-h}N_k(W),\qquad A(W,k)=2^{-h/2}N_k(W).
$$

Here $|x|$ denotes Hamming weight. Set
$B(l,k)=2^{(1-l)/2}\binom lk$ and
$b_s=2\binom{2s}s/4^s$ for integers $s\ge1$, with $b_s=1$ for $s\le0$.
Thus $b_1=1$ and $b_{s-1}/b_s=2s/(2s-1)\le4/3$ for $s\ge2$. Binomial coefficients outside their range are zero.

**Theorem 1.** For $k\ge1$,

$$
 \begin{aligned}
 h\ge2k-1 &\quad\Longrightarrow\quad N_k(W)\le\binom{h+1}k,\\
 n\ge2k,\ h=2k-1-r,\ r\ge0
   &\quad\Longrightarrow\quad
       A(W,k)\le\left(\frac4{3\sqrt2}\right)^r B(2k,k).
 \end{aligned}                                                     \tag{1}
$$

For $h\ge2k$ and $n\ge h+1$, equality in the first line holds exactly for a parity class on $h+1$ coordinates, with the parity of k and all other coordinates fixed at zero. At the boundary $h=2k-1$ other maximizers can occur. The bound fails at $h=2k-2$ for every $k\ge2$.

For the second result let $D_{n,k}$ be the normalized uniform superposition of computational basis vectors of weight k. Stabilizer fidelity means the maximum **squared** inner product with a pure stabilizer, allowing entanglement. A pure stabilizer is a simultaneous eigenvector of n independent commuting Pauli operators.

**Theorem 2.** For $1\le k\le n/2$, let
$Q=\min\{n,\lfloor(2+\sqrt2)k\rfloor\}$. Then

$$
 \max_W A(W,k)=B(Q,k),\qquad
 F_{\rm stab}(D_{n,k})=\frac{2^{1-Q}\binom Qk^2}{\binom nk}.          \tag{2}
$$

The optimal supports are precisely the indicated parity classes on Q coordinates with zeros elsewhere. A stabilizer with such support attains the bound if and only if its phases agree on the weight-k words. The upper half of the cube follows by complementation, and both end states have fidelity one.

For $f:\mathbb F_2^n\to\mathbb F_2$ of degree at most two, define

$$
 \widehat{(-1)^f}(z)=2^{-n}\sum_x (-1)^{f(x)+z\cdot x},\qquad
 H(n,k)=\max_f \sum_{|z|=k}|\widehat{(-1)^f}(z)|.
$$

**Theorem 3.** We have $H(n,k)=H(n,n-k)$, and

$$
 H(n,k)=
 \begin{cases}
 \displaystyle\max_{\substack{k\le l\le n\\ l\ {\rm odd}}} B(l,k),
                     &1\le k<n/2,\\[3pt]
 \displaystyle B(n,k)\frac{n}{\sqrt2(n-1)},&n=2k\ge4,\\
 1,&k=0\ \text{or}\ (n,k)=(2,1).
 \end{cases}                                                       \tag{3}
$$

For every $k\ge1$,

$$
      \sup_n H(n,k)=\max_{\substack{l\ge k\\l\ {\rm odd}}}B(l,k)
           < \frac{2^{1/4}}{\sqrt\pi}\,\frac{(1+\sqrt2)^k}{\sqrt k}. \tag{4}
$$

The ratio of the left and right sides tends to one as k tends to infinity.

### Relation to earlier results

[Linial and Samorodnitsky, Theorem 4.4](https://www.cs.huji.ac.il/~nati/PAPERS/lin_codes.pdf#page=14) established anticoncentration of order $O_\lambda(n^{-1/2})$ for affine dimension $\lambda n$ with $\lambda>1/2$. Their argument includes conditioning on low-rank coordinate sets and a matroid partition. We use this framework and give an exact weight-enumerator estimate on the remaining dual space. [Briggs and Pegden, Theorems 1.2 and 3.4](https://arxiv.org/pdf/1801.09609v3#page=2) obtain exact extremal formulas for fixed weight and sufficiently large rank. For a nonempty set their affine rank is one plus the dimension of its affine hull. Here the binary dimension threshold is explicit and sharp. Consequences for [Brown Kramer, Conjectures 19 and 21](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_17/PDF/v17i1r142.pdf#page=15) are given in Section 6.

The point requiring correction in [Becker, Slote, Volberg and Zhang, arXiv:2412.10842v2, Lemma 5](https://arxiv.org/pdf/2412.10842v2#page=7), also in the [journal version, Section 3.1](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/2000855022968696833-2000855022968696833-7a50c75eaf1febd58d927a6a0e26b4fb.pdf#page=9), already occurs on four coordinates. The affine plane

$$
                  \{(a,1-a,b,1-b):a,b\in\mathbb F_2\}
$$

has four weight-two words, exceeding $\binom32=3$. Its even dimension is compatible with a quadratic Fourier support. In fact it is the support for $(x_1+x_2)(x_3+x_4)+x_2+x_4$. The original Theorem 1 has an independent proof. The numerical upper bound in Theorem 2 is valid by (4). The sharpness assertions in Theorem 2 and Lemma 7 require a different constant, as detailed in Section 5.

## 2. An exact middle-layer estimate

**Lemma 4.** For $n=2l$ and every integer t,

$$
                           p_t(W)\le b_{h+1-l}.                      \tag{5}
$$

For $h<2l$ equality is achievable at $t=l$. If $l\le h<2l$, every equality case has $t=l$ and, up to permutation, consists of $l-s$ independent pairs of unequal bits and a parity class of weight parity s on the other $2s$ bits, where $s=h+1-l$.

For $h\le l$ the construction uses h pairs of unequal bits and fixed remaining bits to reach total weight l. For $l<h<2l$, the asserted construction has dimension $l-s+2s-1=h$ and central probability $b_s$.

### 2.1. Two information sets

Proceed by induction on even length. The case $h\le l$ is immediate. Treat spaces of fixed total parity first. For a space meeting both parities the desired slice belongs to a single parity section of dimension $h-1$, and its probability in the original space loses a factor two. The inequality $b_{h-l}/2<b_{h+1-l}$ suffices.

Let G be a generator matrix of the direction space with h independent rows. Let $\rho(S)$ be the rank of the columns indexed by S. If some nonempty set S of even size satisfies $\rho(S)\le |S|/2$, fix any feasible values on S. The remaining uniform affine space has length $2l-|S|$ and dimension $h-\rho(S)$. Its target weight depends on the chosen values, but the induction bound is always

$$
              b_{h-\rho(S)+1-l+|S|/2}\le b_{h+1-l}.
$$

Averaging proves the result in this case.

Otherwise the columns of G can be partitioned into two independent sets. We give the short exchange argument. Choose disjoint independent sets $I,J$ of maximum combined size. Call any uncovered column free. Allow a free column to be exchanged with a column of either set while maintaining independence. Let R be all columns that can be free in some state reachable by these exchanges. In each state a free column lies in the span of I by maximality. In its unique expansion every column with nonzero coefficient can be exchanged out, so the free column belongs to the span of $I\cap R$. That span is invariant under exchanges, as the entering column has a nonzero coefficient on the one being replaced. The same holds for J. Thus $|I\cap R|=|J\cap R|=\rho(R)$ in the initial state. If any column were free, $|R|>2\rho(R)$. An even R contradicts the assumption. From an odd R of size at least three remove one column to get the same contradiction. A singleton R would be a zero column, which together with any other column also contradicts the assumption.

Extend the two independent sets separately to column bases. Their union covers every coordinate, so their complements are disjoint. Each complement is an information set for the orthogonal complement D of the direction space. Indeed the only dual word supported on a column basis is zero. With $j=n-h$ and $c=n-2j=2(h-l)>0$, permute coordinates so that each dual word has the form $(x,y,z)$ with both x and y ranging bijectively over $\mathbb F_2^j$ and z of length c. Since D contains the all-ones word, every coordinate of z is a nonzero linear form in x and also in y.

### 2.2. The weight enumerator

For $0\le v\le1$ we claim

$$
              \sum_{u\in D}v^{|u|}
                    \le(1+v^2)^{j-1}(1+v^{c+2}).                  \tag{6}
$$

The left side is at most the average of the two sums with exponents $2|x|+|z|$ and $2|y|+|z|$, by the arithmetic-geometric mean inequality. Dividing the first of these sums by $(1+v^2)^j$ gives $\mathbb E v^{|z|}$ under independent Bernoulli inputs x of bias $p=v^2/(1+v^2)$. A nonzero linear form on a inputs has probability $(1-(1-2p)^a)/2\ge p$ of taking value one. Convexity gives

$$
                 \mathbb E v^{|z|}
             \le c^{-1}\sum_i\mathbb E v^{cz_i}\le 1-p+p v^c .
$$

The same bound holds in the y parametrization, proving (6).

For any $w\in W$, character orthogonality gives

$$
 \mathbb E_{X\in W}e^{i\theta |X|}
   =\sum_{u\in D}(-1)^{u\cdot w}
       \left(\frac{1+e^{i\theta}}2\right)^{n-|u|}
       \left(\frac{1-e^{i\theta}}2\right)^{|u|}.
$$

Put $a=|\cos(\theta/2)|$ and $b=|\sin(\theta/2)|$. After the triangle inequality we may assume $a\ge b$ by complementation in D. Apply (6) at $v=b/a$. The absolute value is at most

$$
                    (a^2+b^2)^{j-1}(a^{c+2}+b^{c+2})
                       =a^{2s}+b^{2s},\qquad s=h+1-l.
$$

Integrating against $e^{-it\theta}$ with normalized measure gives (5), since the two absolute majorant terms each integrate to $\binom{2s}{s}/4^s$.

### 2.3. Equality and odd length

For $h=l$, equality means constant weight. Expressing each coordinate as an affine function of h independent bits, constancy of the sum of the coordinate signs forces each nonzero linear part to occur equally often with the two signs, by character orthogonality. There must be h independent parts and only $2h$ positions. They give exactly h independent unequal pairs.

For $h>l$ the parity reduction was strict. If the low-rank set S was used, equality requires $\rho(S)=|S|/2$ and equality for every remaining fiber. Those fibers have dimension strictly larger than half their length and fixed parity. Induction puts their required weight at their own center, so the projection onto S has constant weight. The half-dimensional case just proved gives unequal pairs on S. All remaining fibers have the same direction. The pairs in each are recovered from the weight-two words of its dual, because the residual parity block has length $2s\ge4$. Their signs and the parity of the residual block are forced by equality. The fibers are thus identical, which proves the product description.

In the two-information-set case, equality of the integral requires equality in (6) for $0<v<1$ by continuity. The arithmetic-geometric mean step forces $|x|=|y|$ for every word. The invertible linear transformation from x to y is therefore a permutation. Strict convexity forces all coordinates of z to agree, and equality in the Bernoulli estimate forces their common form to read a single bit. Hence D is spanned by the indicators of $j-1$ disjoint pairs and one block of length $2s$. Each block has fixed parity in W. For the largest block the central binomial coefficient is uniquely maximal, so the required weight of that block must be s for every choice on the pairs. Thus all pairs are unequal and $t=l$.

At odd length $n=2k+1$ lift W to the affine space

$$
       \{(x,1):x\in W\}\ \cup\ \{(\mathbf1+x,0):x\in W\}.
$$

Its dimension is $h+1$ and its middle-layer probability equals $p_k(W)$. Hence $p_k(W)\le b_{h+1-k}$. For $h\le2k-1$ append a fixed zero to an even-length optimizer. For $h=2k$ take the full parity class of parity k. These attain the bound.

## 3. A dimension threshold for an arbitrary layer

Start with $n\ge2k$ and $h=2k-1-r$, $r\ge0$. Write $(m,d,q)$ for the current length, affine dimension and requested weight. The initial values are $(n,h,k)$. Stop at $m=2q$ or $m=2q+1$, where Section 2 gives $p_q\le b_{d+1-q}$. Also stop at $q=0$, since $p_0\le2^{-d}\le b_{d+1}$. At any other step $\delta=m-2q\ge2$.

If there is a constant coordinate, delete it and subtract its value from q. Both dimension and layer probability are preserved. Otherwise, for each i restrict to coordinate i equal to zero and delete it to obtain a $(d-1)$-dimensional space $W_i$. Counting each target word once at each zero gives

$$
 p_q(W)=\frac{m}{2(m-q)}\,\frac1m\sum_{i=1}^m p_q(W_i)
       \le\frac{2q+\delta}{2(q+\delta)}\max_i p_q(W_i).              \tag{7}
$$

Continue along a maximizing branch and call this a dimension drop. The factor is at most one, increases with q and decreases with $\delta$.

Suppose there are t drops and a deletions of a constant one. Put $u=t-a$. The final bound is $b_{k-u-r}\le(4/3)^r b_{k-u}$. If $u\le0$ this proves the probability estimate $p_k(W)\le(4/3)^r b_k$. Otherwise, immediately before drop p for $1\le p\le u$, the current excess length is at least $u-p+2$. Indeed $t-p+1$ drops remain including this one, each reducing the excess by one, there are at most a increases from deleted ones, and the terminal excess is at least one when a drop occurred. Thus the total product of drop factors is at most

$$
                      \prod_{i=2}^{u+1}\frac{2k+i}{2(k+i)} .
$$

One can stop the product at $i=k$ because $b_s=1$ for $s\le1$. For $2\le i\le k$,

$$
 \frac{2k+i}{2(k+i)}\,\frac{b_{k-i+1}}{b_{k-i+2}}
       =\frac{(2k+i)(k-i+2)}{(k+i)(2k-2i+3)}\le1.
$$

The denominator minus the numerator is $(i-1)(k-i)$. Multiplying these inequalities proves the probability estimate, including $k=1$ by the empty product rule. Multiplication by $2^{h/2}$ gives the second line of (1).

At $h=2k-1$ the estimate is exactly $N_k\le\binom{2k}k$. If the ambient length is only $2k-1$, the whole space is forced and the inequality also holds. For $h\ge2k$ use induction on k and then h. Delete all constant coordinates. If a positive number of ones is deleted, apply the smaller-weight bound, strictly below $\binom{h+1}k$ by monotonicity in this range. Target weight zero or a negative weight is immediate. With only zeros deleted, let m be the remaining length. If $m=h$ the full space gives $\binom hk$. Otherwise counting zeros and applying the result at dimension $h-1$ give

$$
            N_k\le\frac m{m-k}\binom hk\le\binom{h+1}k .
$$

Equality requires $m=h+1$ and all weight-k words in these positions. Their differences include all $e_i+e_j$, so they affinely span the parity hyperplane. This proves the asserted equality classification.

To see that the dimension threshold is sharp, take $n=2k$ and require the first pair to be unequal and the other $2k-2$ positions to have total parity $k-1$. Then $h=2k-2$ and

$$
           N_k=2\binom{2k-2}{k-1}
                     =\frac{2k}{2k-1}\binom{2k-1}k .
$$

Every such example has even dimension. At $h=2k-1$ a related example on $2k+1$ bits, with an unequal pair and $2k-1$ remaining bits of parity $k-1$, attains equality without a fixed zero. This explains why the uniqueness assertion starts one dimension higher.

## 4. The quantum and Fourier optimizations

A pure stabilizer has constant modulus on its affine computational support. Indeed its diagonal stabilizers specify affine constraints and the translation parts of its stabilizers act transitively on their solutions. The two ranks sum to n by maximality. Conversely, the uniform positive vector on any affine support is obtained from a tensor product of plus and zero states by a reversible affine transformation, hence is a stabilizer. It follows that the best overlap with the Dicke state is $\max_W A(W,k)/\sqrt{\binom nk}$. Equality in the triangle inequality requires agreement of the phases on the target words.

By (1), $h<2k-1$ is strictly suboptimal compared with the parity class on $2k$ bits. For $2k-1\le h<n$, the largest possible $A$ is $B(h+1,k)$, and the full space gives $B(n,k)/\sqrt2$. Since

$$
                 B(l,k)/B(l-1,k)=\frac{l}{\sqrt2(l-k)}
                             \quad(l>k),
$$

the peak is unique at the Q of (2). If $n>2k$ then $Q>2k$ and the equality classification of Theorem 1 applies. At $n=2k$ the optimal hyperplane must contain the entire middle layer. This proves Theorem 2.

A useful consequence is multiplicativity with an arbitrary pure remainder. For every nonnegative computational vector x and every vector y,

$$
                            D(x\otimes y)=D(x)D(y),
 \qquad D(v)=\max_{s\ {\rm stab}}|\langle s,v\rangle|.
$$

Measure the first part of any joint stabilizer in the computational basis. The outcomes are uniform on an affine space and the normalized conditional states are stabilizers. The triangle inequality and nonnegativity of x bound the result by the claimed product. Product columns give equality. This fiber argument also appears in [Eriksson, version 1](https://airr.science/papers/ARR-2026-1QCYDHC8HD83JB5A/versions/v1/), which discusses weight one and weight two. It makes (2) applicable to products of different Dicke states with an unrestricted tail.

For a Boolean quadratic f, the polarization
$f(x+y)+f(x)+f(y)+f(0)$ is alternating bilinear. On squaring the modulus of a Walsh coefficient, sum first over x at a fixed difference y. Only y in the radical survive. The sum on that radical selects a single affine class in frequency space, of dimension equal to the rank h of the polarization. All its nonzero coefficients have modulus $2^{-h/2}$. The rank is even by splitting off symplectic pairs. Conversely, any even-dimensional affine support occurs, starting with $\sum_{j=1}^{h/2}x_{2j-1}x_{2j}$, making an invertible linear change and adding a linear term. Thus $H(n,k)$ optimizes A over even h. Adding the sum of all variables complements the level.

If $n\ge2k+1$, then $B(2k+1,k)>B(2k,k)$, while an even-dimensional full space gives $B(n,k)/\sqrt2<B(n-1,k)$. All remaining optimal even dimensions are covered by the first line of (1), and odd support lengths are attainable. Two odd lengths can tie, for instance 19 and 21 when $k=6$ and $n\ge21$.

If $n=2k\ge4$, for even $h\le n-2$ the bound $2^{h/2}b_{h+1-k}$ in (5) is strictly increasing in h, since the ratio at every unit increase is at least $3\sqrt2/4$. At $h=n-2$ the unequal pair construction attains it and yields $B(n,k)n/(\sqrt2(n-1))$. This is larger than the full-space value $B(n,k)/\sqrt2$. Lemma 4 also classifies the optimum. For $(n,k)=(2,1)$ the two singletons at level one and the full space all attain one. This proves (3). Appending unused variables preserves the value of a given phase, so taking the supremum gives the equality in (4).

## 5. The optimal uniform constant

Let $p=1-1/\sqrt2$, $q=1-p$, and $L=\lfloor k/p\rfloor\ge3k$. The identity

$$
           B(l,k)=\sqrt2(1+\sqrt2)^k\Pr\{\operatorname{Bin}(l,p)=k\}
$$

holds exactly. Dropping the parity constraint permits the peak L. Let $\rho_j$ be the remainder in logarithmic Stirling's formula with main term $(j+1/2)\log j-j+\log(2\pi)/2$. The bounds $1/(12j+1)<\rho_j<1/(12j)$ and monotonicity follow by summing

$$
     \rho_j-\rho_{j+1}
            =\sum_{a\ge1}\frac{(2j+1)^{-2a}}{2a+1}.
$$

For the upper bound replace every denominator by three. For the lower bound keep just the first term and compare with $1/(12j+1)-1/(12j+13)$.

Using $\rho_L<\rho_{L-k}$ and dropping the nonpositive relative entropy term in the binomial probability gives

$$
 \begin{aligned}
 \log\!\left(\sqrt{2\pi kq}\Pr\{\operatorname{Bin}(L,p)=k\}\right)
   &\le\frac12\log\frac{q}{1-k/L}-\frac1{12k+1}\\
   &\le\frac{p}{2(L-k)}-\frac1{12k+1}<0 .
 \end{aligned}
$$

Here $k-pL<p$, $L-k\ge2k$, and $p/4<1/13$. This proves the strict bound in (4) for every positive k. An odd integer within one of $k/p$ has relative entropy cost $O(1/k)$ in Stirling's expansion and gives the matching limit. Thus the optimal constant is a supremum and is never attained.

In [Becker et al., arXiv:2412.10842v2, Lemma 7 and equation (3.5)](https://arxiv.org/pdf/2412.10842v2#page=8), the prefactor is enlarged using $\alpha<1$, whereas the exponential factor requires $\alpha\to2-\sqrt2$ to approach optimality. These cannot both saturate. The ratio to the claimed bound with coefficient $\sqrt{2/\pi}$ has supremum $2^{-1/4}$, even when optimizing over the dimensions. This correction preserves the exponential base.

## 6. A further exact range and binary linear codes

For $n\ge2k$ and $(3k+1)/2\le h\le2k-1$, put $s=h+1-k$. Then

$$
                        \max_{\dim W=h}p_k(W)=b_s.                  \tag{8}
$$

For the upper bound use the path in Section 3 but keep its final factor $b_{s-u}$. If $u\le0$ the result follows immediately. Otherwise $s\ge3$ and $k\le2s-3$. For $2\le i\le s-1$ each step satisfies

$$
 \frac{2k+i}{2(k+i)}\frac{b_{s-i+1}}{b_{s-i+2}}\le1
                        \quad\Longleftrightarrow\quad i(s-i+1)\ge k.
$$

The latter holds at both endpoints and hence throughout. If the product reaches $i=s$ we need the full inequality
$\prod_{i=2}^s(2k+i)/(2(k+i))\le b_s$.
The left side increases with k. At $k=2s-3$ its ratio to the right side is

$$
              R_s=\frac{2^s\binom{5s-6}{2s-3}}
                         {\binom{4s-5}{2s-3}\binom{2s}{s}}.
$$

The first three values are $24/25,104/105,10336/10395$. For $s\ge5$ the ratio

$$
 \frac{R_{s+1}}{R_s}=
 \frac{5(5s-4)(5s-3)(5s-2)(5s-1)(s+1)}
 {12(3s-2)(3s-1)(4s-3)(4s-1)(2s+1)}
$$

is less than one. For an integer certificate, the denominator minus the numerator has coefficients
$109032,434784,670440,542592,228624,39720$ in the basis $\binom{s-5}{i}$ in increasing order. Appending zeros to an even middle-layer construction gives the lower bound in (8).

Let $M(n,d,w)$ be the maximum number of weight-w words in a binary linear code of length n and dimension d. For $w\ge1,\ n\ge d\ge2w$, Theorem 1 gives

$$
 M(n,d,w)=
 \begin{cases}
 \binom dw,&w\ \text{odd or } n=d,\\
 \binom{d+1}w,&w\ \text{even and }n\ge d+1 .
 \end{cases}                                                       \tag{9}
$$

For odd weight, intersect with odd parity to get an affine space of dimension $d-1$ if the section is nonempty. The full space on d coordinates, padded by zeros, attains the bound. For even weight use Theorem 1 on the code itself and take the even code on $d+1$ coordinates when available. When $n=d$ the only code is the full space.

This proves the formula in [Brown Kramer, Conjecture 19](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_17/PDF/v17i1r142.pdf#page=15) after separating the necessary $n=d$ boundary for even w. For odd $w\le n/2$ one also obtains $M(n,d,w)=2^{d-1}b_{d-w}$ for $1\le d\le n$ when $n=2w$ or $2w+1$, and for arbitrary $n\ge2w$ when $(3w+3)/2\le d\le2w$. The attaining affine space has fixed odd parity and its linear span increases the dimension by one. If $1\le d\le w+1$, use $d-1$ unequal pairs and enough frozen ones to reach weight w. These statements agree with the corresponding cases of [Conjecture 21](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_17/PDF/v17i1r142.pdf#page=18). Section 7 treats parts of the remaining range.

## 7. Low excess dimension and small weights

Here is another exact range, using two-coordinate restrictions. With $s=h+1-k$,

$$
              p_k(W)\le b_s
       \quad\text{if }s\le4\ \text{or}\ 0\le k\le40.                \tag{10}
$$

There is no restriction on the length. For $n\ge2k$ and $h\le2k-1$ the padded central example attains this bound. We use a minimal-counterexample argument because an unequal-pair restriction may cost **two** dimensions, even though it fixes only one parity.

### 7.1. Coordinate signs and toggles

Among counterexamples in the indicated union of ranges, minimize k, then h, then n. Necessarily $s\ge2$ and $k\ge1$. Delete any constant zero. A constant one could be deleted while reducing k by one, followed by restricting to a half of dimension $h-1$ with at least the old probability, preserving s. A pair of always unequal coordinates can likewise be deleted, reducing the dimension by at most one, and one can again take a better half if needed. Hence none of these cases occurs.

For X uniform on W set $Z_i=(-1)^{X_i}$, $T=\sum_i Z_i$, $\delta=n-2k$, $P=\Pr(T=\delta)>b_s$. Denote conditional means of $Z_i$ and $Z_i Z_j$ given $T=\delta$ by $a_i$ and $a_{ij}$. Restricting to $X_i=1$ and deleting i preserves s and decreases k. The new layer probability is at most $b_s<P$. The original coordinate is unbiased. Restricting to $X_i=0$ instead decreases h and s by one. Thus

$$
                0<a_i< b_{s-1}/b_s-1=1/(2s-1).
$$

In particular $\delta>0$ and $n>(2s-1)\delta$.

Partition coordinates into classes by declaring $i\sim j$ when $e_i+e_j$ belongs to the direction space of W. This is an equivalence relation. If two coordinates are identical, $a_{ij}=1$. Otherwise the event $X_i\ne X_j$ has probability $1/2$, since always opposite pairs were excluded. Restrict to it and delete the pair, reducing k by one. The dimension after deletion is $h-1$ if the pair is not in the same class, and $h-2$ if it is. Indeed the kernel of deletion inside the restricted direction space can contain only the simultaneous toggle. Minimality thus gives

$$
 a_{ij}>0\quad(i\not\sim j),\qquad
 a_{ij}>-1/(2s-1)\quad(i\ne j,\ i\sim j).
$$

If i belongs to a class of size t, then
$\delta a_i=1+\sum_{j\ne i}a_{ij}\ge1-(t-1)/(2s-1)$,
so $\delta>2s-t$. Each class of size t contributes at least $t-1$ independent directions on its own coordinates. If all classes had size at least two, then $2h-n\ge\sum_{\rm classes}(t-2)\ge t-2$ for any one class. As $2h-n=2s-2-\delta$, this contradicts $\delta>2s-t$. There is a singleton class, hence

$$
                  \delta\ge2s,\qquad k>(s-1)\delta\ge2s(s-1).      \tag{11}
$$

This excludes $s\ge5$ in the proposed small-weight range.

### 7.2. Conditional concentration within toggle classes

We need only treat $s=2,3,4$, where $(b_2,b_3,b_4)=(3/4,5/8,35/64)$. Put $D=\mathbb E T^2$. There are no constant bits or opposite pairs. Thus D counts ordered identical-coordinate pairs, including the diagonal, and $D\ge n$ by orthogonality of distinct linear characters. Write $B=\sum_{\rm classes} t(t-1)$. The conditional estimates, counting identical coordinates at their full contribution, give

$$
 D-\frac{B}{2s-1}\le\delta^2
                      \le D\frac{1-P}{P}<D\frac{1-b_s}{b_s}.        \tag{12}
$$

The upper estimate follows by conditioning the zero-mean variable T on the event and its complement, then using the second moment. If all classes have size at most two, $B\le n\le D$, and (12) is impossible for each of the three s.

Each class of size t permits all even flips on those coordinates. Conditional on a coset of this flip subgroup, the bits in the class are uniform in a parity class. The largest conditional point probability of their weight is at most $2^{1-t}\binom{t}{\lfloor t/2\rfloor}=b_{\lceil t/2\rceil}$. Thus $t\le2s-2$ and a class containing a triple is possible only for $s=3,4$.

Choose a triple in such a class. Suppose four disjoint pairs can also be chosen, disjoint from the triple, each pair in some common toggle class. Condition on cosets of the subgroup generated by the even flips on the triple and the simultaneous flips on those four pairs. The five groups of coordinates now vary independently. The triple contributes two weights separated by two, with probabilities $1/4$ and $3/4$ in some order. An unequal pair is fixed in weight, while an equal pair contributes an independent fair choice of zero or two. If there are m equal pairs, the largest conditional probability of any total weight is bounded respectively for $m=0,1,2,3,4$ by

$$
                      3/4,\quad 1/2,\quad 7/16,\quad 3/8,\quad 11/32.
$$

These numbers follow by convolving the two triple probabilities with the fair binomial law of order m. All are at most $3/4-13m/128$. Each pair is equal with probability at least $1/2$ before conditioning, so the average upper bound is at most $35/64$, a contradiction.

Consequently, outside the selected triple's class the sum of $\lfloor t/2\rfloor$ over other classes is at most three. For $s=3$ the class sizes are at most four, so $B\le12+3\cdot6=30$. For $s=4$ they are at most six, so $B\le30+3\cdot10=60$. Equation (12) now implies $D<15$ for $s=3$ and $D<50$ for $s=4$. But $D\ge n>(2s-1)2s$ by (11). This proves (10).

For odd weight w and $n\ge2w$ the odd-coset argument consequently gives Brown Kramer's proposed values also when $d\le w+4$ or $w\le39$. For $w>n/2$ the same reasoning applies to the smaller weight after complementing the odd affine section and complementing the optimizer back before taking its linear span. For instance all lengths with $\min(w,n-w)\le40$ are covered for odd w, using the full-space count separately and the parity class on $d$ coordinates for the large-dimension affine optimizer. At weight zero in the complemented problem use a singleton and extend the resulting code to the prescribed dimension if needed. Our argument does not settle the full odd-weight conjecture.

## Research disclosure

This manuscript was developed with OpenAI Codex for mathematical derivation, exposition and computational checks. It has not undergone independent human peer review or formal verification. No priority claim is made.
