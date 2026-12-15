# A conjugation defect in the regularized relative entropy of magic

*Research manuscript · Review draft · 16 December 2026*

## Abstract

We construct states whose regularized relative entropy of magic is strictly subadditive with their complex conjugates. The construction includes an explicit rank-four mixed state on three qubits and a Haar event of probability greater than 0.12 on twelve qubits. A conjugate pair has an exact regularized cost determined by the physical dimension and the rank of a projector. A single orientation has strictly greater than half that cost. The upper bound averages Bell vectors over permutations of copies. For the lower bound we study near equality in the multiplicativity of the maximal normalized stabilizer-code compression. A linear-algebra argument for product distributions forces the resulting Clifford transformation to differ from a block permutation and single-block Cliffords by sublinear binary rank. A single-block incompatibility with conjugation then forces an exponential gap. The proof concerns a regularized quantity and uses no one-copy nonadditivity premise.

## 1. Definitions and results

All logarithms are natural. A stabilizer code is the common positive eigenspace of a commuting group of signed Pauli operators excluding $-I$. Its orthogonal projector is called a code projector, with the identity included. Rank-one code projectors are pure stabilizers. Write $\mathcal M_m$ for their convex hull on m qubits. For a density operator $\rho$ on m qubits let

$$
 R(\rho)=\min_{\omega\in\mathcal M_m}D_{\rm U}(\rho\Vert\omega),\qquad
 R^\infty(\rho)=\lim_{n\to\infty}\frac1n R(\rho^{\otimes n}).
$$

Here $D_{\rm U}$ is Umegaki relative entropy, infinite on a support violation. The limit is an infimum by subadditivity. Complex conjugation in the computational basis preserves the stabilizer dictionary, so $R^\infty(\rho)=R^\infty(\bar\rho)$.

**Theorem 1.** Use the seven Hermitian Pauli operators

$$
 (\Gamma_1,\ldots,\Gamma_7)=(XII,YII,ZXI,ZYI,ZZX,ZZY,ZZZ).
$$

Put $a_j=\sqrt{(100+j)/728}$ for $1\le j\le7$ and set

$$
                  P=\tfrac12(I+\sum_{j=1}^7 a_j\Gamma_j),
                  \qquad \rho=P/4 .
$$

Then P is a rank-four projector on three qubits and

$$
               R^\infty(\rho\otimes\bar\rho)=\log 2
                         <2 R^\infty(\rho).                         \tag{1}
$$

**Theorem 2.** For a Haar-distributed unit vector u on m qubits, the following holds with probability tending to one as m tends to infinity. With $\rho=|u\rangle\langle u|$,

$$
              R^\infty(\rho\otimes\bar\rho)=m\log 2
                          <2 R^\infty(\rho).                        \tag{2}
$$

The conclusion also holds with probability greater than $0.12$ at $m=12$, as proved in Section 10. In each instance m is fixed before the number of identical copies tends to infinity. We obtain a strict gap depending on the chosen state. No dimension-uniform lower bound on the gap is claimed.

### Prior work and scope

[Heimendahl, Montealegre-Mora, Vallentin and Gross](https://arxiv.org/abs/2007.04363) use a conjugate-pair obstruction to multiplicativity of stabilizer extent. [Deckers, Neumann, Kampermann and Bruß](https://arxiv.org/abs/2605.22392) study nonadditivity of the unregularized relative entropy. Seven anticommuting Pauli operators occur in [The Omega Institute's boundary Rényi example](https://www.trureturing.org/research/rubboli-takagi-tomamichel-2024-magic-additivity-refutation/) and in [Yu, Theorem 11](https://zenodo.org/records/24703201/files/Yu_2026_stabilizer_alignment_two_qubits.pdf#page=7). In particular Yu treats the equal-coefficient projector and gives the one-copy joint value $\log 2$ for the conjugate pair. We use unequal coefficients to obstruct Clifford equivalence to the conjugate. With equal coefficients this obstruction disappears. The one-copy gap by itself does not establish (1).

Our main structural input is the multiplicativity of the largest normalized stabilizer-code compression proved by [Yu, Theorem 6](https://zenodo.org/records/24703201/files/Yu_2026_stabilizer_alignment_two_qubits.pdf#page=5). We give the argument and isolate two strictness conditions. The classical part uses a common independent set argument and a linearity test, both proved below.

## 2. A criterion for a strict exponential loss

Put $d=2^m$. For a positive semidefinite operator A on m qubits define

$$
 d_+(A)=\max_{s\ {\rm stab}}\langle s|A|s\rangle,\qquad
 M(A)=\max_\Pi\frac{\|\Pi A\Pi\|_{\rm HS}}{\sqrt{\operatorname{rank}\Pi}},
$$

where the second maximum is over code projectors. Let $V=\mathbb F_2^{2m}$ with its usual nondegenerate alternating form $[\cdot,\cdot]$. Choose Hermitian Pauli representatives $W_z$ with $W_0=I$. Associate to nonzero A the probability distribution and its Fourier transform

$$
 p(z)=\frac{|\operatorname{Tr}(AW_z)|^2}{d\,\operatorname{Tr}(A^2)},
 \qquad \widehat p(v)=\sum_{z\in V}p(z)(-1)^{[v,z]} .
$$

Pauli orthogonality gives normalization. Let $q=\max_{v\ne0}|\widehat p(v)|$ and $\mathcal H=\{v\ne0:|\widehat p(v)|>q^2\}$.

**Proposition 3.** Assume the following four properties.

1. Only the identity code attains $M(A)$. In particular $M(A)=\|A\|_{\rm HS}/\sqrt d$.
2. No Clifford conjugate of A factors as a tensor product across a nontrivial partition of the m qubits.
3. There is no Clifford C with $C\bar A C^\dagger=A$.
4. $0<q<1$, and $\mathcal H$ spans V and is indecomposable. The last condition means that for each partition of $\mathcal H$ into two nonempty sets, their linear spans intersect nontrivially.

Then some $\epsilon>0$, depending on A, satisfies

$$
               d_+(A^{\otimes n})\le e^{-\epsilon n} M(A)^n
                             \qquad(n\ge1).                         \tag{3}
$$

The next three sections prove the proposition. Sections 6 and 7 convert it to a regularized entropy gap and verify the two families.

## 3. A strict local version of the code compression estimate

### 3.1. The code decomposition

For a code on a bipartition A and B, make local Clifford changes so that a basis of its range is

$$
       |i,x,y\rangle_{\rm enc}
          =D^{-1/2}\sum_{r=1}^D
                     |i,r,x,0\rangle_A |i,r,y,0\rangle_B .
                                                                    \tag{4}
$$

The ranges of $i,r,x,y$ have sizes $K,D,a,b$, all powers of two, including size one. The two zero strings may have different lengths. The rank is $Kab$. The stabilizers supported only on B fix exactly its zero string, leaving a B code of rank $KDb$.

For justification, first decode the stabilizers supported entirely on either side to fixed zero qubits. After clearing their labels the remaining isotropic subgroup projects injectively to both local binary phase spaces. The two projected subspaces carry identical alternating forms under the correspondence of labels. Split each into paired symplectic coordinates and a radical, respecting that correspondence. Extend the paired coordinates and the isotropic radical to local symplectic bases. Local Clifford changes implementing these bases yield Bell pairs, one matched Z constraint per radical coordinate, and unused qubits. Pauli sign corrections fix the chosen eigenspaces. This gives (4). In these coordinates the rank of the projection of the original label space to A equals $f+\log_2 K+2\log_2 D$, where f is the number of fixed qubits on A. In particular, on m qubits that rank is zero exactly when all A qubits are free, and is $2m$ exactly when every A qubit is paired. The stabilizer-code normal form is also given in [Bravyi et al., Section 6.2](https://arxiv.org/pdf/1808.00128#page=39).

### 3.2. Compression and the strict factor

Use G and H for positive operators on the two sides in the coordinates of (4). Let $G_{ij}$ denote the matrix between sectors j and i with the fixed qubits set to zero, using indices $(r,x)$, and analogously for H. If C is the compression of $G\otimes H$ in (4), then

$$
 C_{ij}[xy,x'y']=D^{-1}\sum_{r,s}
       G_{ij}[rx,sx']H_{ij}[ry,sy'],\qquad
 D^2\|C_{ij}\|_{\rm HS}^2
       \le\|G_{ij}\|_{\rm HS}^2\|H_{ij}\|_{\rm HS}^2 .              \tag{5}
$$

Writing $G_{ij}=B_i^\dagger B_j$ with $B_i=G^{1/2}$ composed with the sector embedding gives

$$
 \|G_{ij}\|_{\rm HS}^2
       \le \|G_{ii}\|_{\rm HS}\|G_{jj}\|_{\rm HS}
       \le Da\,M(G)^2 .
$$

The first inequality is Hilbert–Schmidt Cauchy–Schwarz for $B_iB_i^\dagger,B_jB_j^\dagger$. The sum of $\|H_{ij}\|_{\rm HS}^2$ is $\|\Pi_B H\Pi_B\|_{\rm HS}^2$, where $\Pi_B$ fixes exactly the frozen B qubits. Thus

$$
 \frac{\|C\|_{\rm HS}}{\sqrt{Kab}}
   \le M(G)\frac{\|\Pi_B H\Pi_B\|_{\rm HS}}{\sqrt{KDb}}.            \tag{6}
$$

This is the compression argument of Yu. Maximizing and taking product codes in the opposite direction gives $M(G\otimes H)=M(G)M(H)$.

Now fix G to be a Clifford conjugate of the operator A of Proposition 3. If the projected label rank lies strictly between zero and $2m$, the right side of (6) can be multiplied by a constant $\lambda<1$ depending only on A. Indeed, if $f+\log_2 K>0$, each sector on A has dimension $Da<2^m$, so hypothesis 1 gives a strict loss in the second inequality following (5). Otherwise $K=1$, $1<D<2^m$, and $a>1$. Flatten G as a matrix with row index $(x,x')$ and column index $(r,s)$. The contraction in (5) can be bounded using the operator norm of this flattening in place of its Hilbert–Schmidt norm. The ratio is strictly below one by hypothesis 2, because equality would mean rank one and hence tensor factorization. There are only finitely many local Clifford choices modulo phase and finitely many splits. Both losses are uniform over the size, code and operator of the other side.

### 3.3. From a stabilizer to a nearly full Bell cut

Suppose (3) fails. The ratios $d_+(A^{\otimes n})/M(A)^n$ are at most one and supermultiplicative. There is an unbounded sequence of even n along which a pure stabilizer attains expectation at least $e^{-o(n)}M(A)^n$. To see this, repeat any block whose per-copy log loss is arbitrarily small, doubling it if needed.

Let L be its stabilizer label space, of dimension $mn$. Remove one m-qubit block at a time, replacing the code on the remaining side by the code $\Pi_B$ from (6). The new label space consists of the previous labels that vanish on the removed block, restricted to the remaining blocks. In (6) the local change of coordinates on the entire remaining side can be undone simultaneously on its code and its operator. Thus the operator at the next step is again the original product on the remaining physical blocks. The label-space dimension drops by the rank of the corresponding projection. By (6) and its strict version, **in every removal order** the number of drops strictly between zero and $2m$ is $o(n)$.

Greedily take full drops as long as one exists, collecting the chosen blocks in S. Once there are no full drops none can reappear, since the remaining label space only shrinks. The remaining dimension is at most $(2m-1)o(n)$, whence $|S|=n/2-o(n)$. The projection of L to S has full rank $2m|S|$. There is no nontrivial stabilizer supported in S, by isotropy and nondegeneracy of the form on S. Thus the marginal on S is maximally mixed.

Extend S to a set of exactly $N=n/2$ blocks. Across the resulting balanced bipartition the Schmidt rank is at least $2^{m|S|-m(N-|S|)}$, since moving a qubit across the cut changes the rank by at most a factor two in either direction. In the pure case of (4) there are therefore only $o(N)$ frozen qubits on each side and all other qubits are Bell paired. Expand each pair of frozen zeros as $(|\Phi^+\rangle+|\Phi^-\rangle)/\sqrt2$. This writes the state as a sum of maximally entangled stabilizers with coefficient absolute sum $e^{o(N)}$. For a positive operator the square root of its expectation is a seminorm, so at least one of these stabilizers still attains $e^{-o(N)}M(A)^{2N}$.

A maximally entangled stabilizer is a Clifford on one half of standard Bell pairs, by transposing the other local Clifford. Bell contraction now yields an $mN$-qubit Clifford U satisfying

$$
 \frac{\operatorname{Tr}\!\left[A^{\otimes N} U
                    \bar A^{\otimes N} U^\dagger\right]}
      {(\operatorname{Tr} A^2)^N}\ \ge\ e^{-o(N)} .                 \tag{7}
$$

Here $M(A)^2=\operatorname{Tr}A^2/d$ and the Bell expectation carries the factor $d^{-N}$. The remaining obstruction is the possible mixing of many blocks by U.

## 4. Rigidity for a linear transform of a product distribution

The next lemma concerns classical probability distributions. It uses the binary phase space only as a fixed vector space of dimension $b=2m$, equipped with a nondegenerate pairing to index its characters.

**Lemma 4.** Let p be a fixed distribution on V satisfying hypothesis 4. Suppose $T:V^N\to V^N$ is invertible over $\mathbb F_2$ and

$$
           \sum_x \sqrt{p^{\otimes N}(x)p^{\otimes N}(Tx)}
                                     \ge e^{-o(N)}.                 \tag{8}
$$

There is a block permutation followed by a block diagonal map differing from T by a matrix of binary rank $o(N)$. If T is symplectic for the orthogonal sum form, the local maps may be taken symplectic.

### 4.1. A common independence obstruction

Normalize the summands in (8) to obtain a probability Q. The sum of the relative entropies of Q and $T_*Q$ to $p^{\otimes N}$ is minus twice the logarithm of the sum in (8). Each divergence is therefore $o(N)$. By the chain rule or entropy subadditivity, the sum of the relative entropies of the output marginals to p is $o(N)$, so their total variation distances sum to $o(N)$ by Pinsker and Cauchy–Schwarz.

Make a row matrix W with one row for each output block i and each $v\in\mathcal H$. It is the pullback of the binary functional $[v,(Tx)_i]$ on the inputs. Sign its character by $\operatorname{sgn}\widehat p(v)$ and denote the resulting functions by $\chi_j$. Set $c=\min_{v\in\mathcal H}|\widehat p(v)|>q^2$. For any subfamily of l rows,

$$
                  \sum_j\mathbb E_Q\chi_j\ge c l-o(N),              \tag{9}
$$

uniformly, since each output contributes only a fixed number of rows.

Partition the input blocks arbitrarily as I and its complement. We claim the maximum number of rows independent on both column sets is $o(N)$, uniformly in the partition. If l rows are independent on both sides, select l independent columns on the first side. Keep one from each represented block, giving at least $l/b$ columns, then select the same number of rows on which they form an invertible minor. These rows are still independent on the second side. Repeat there. After the second row restriction one can again extract a square invertible minor from the retained first-side columns. The result is $k\ge l/b^2$ rows with two invertible minors U and V on disjoint blocks, each using just one column per block.

For $0<t<1/2$, expand the product of the k factors $1+t\chi_j$ and use independence of the input blocks under the product law. If a binary row vector a selects a subset of the k characters, the product expectation has absolute value at most $q^{|aU|+|aV|}$. Every nonzero selected column bit witnesses a distinct nontrivial block character. Consequently

$$
 \mathbb E_{p^{\otimes N}}\prod_j(1+t\chi_j)
     \le \sum_{a\in\mathbb F_2^k}t^{|a|}q^{|aU|+|aV|}
     \le (1+tq^2)^k .                                               \tag{10}
$$

For the last inequality apply Cauchy–Schwarz with weights $t^{|a|}$. Each squared sum is maximized when the two decreasing lists $t^{|a|}$ and $q^{2|a|}$ are aligned, because multiplication by an invertible matrix permutes the list. No independence of the output characters under Q was assumed.

The relative entropy inequality applied to the positive product gives

$$
 o(N)\ge \sum_j\mathbb E_Q\log(1+t\chi_j)-k\log(1+tq^2)
             \ge k[t(c-q^2)-2t^2]-o(N).
$$

Here (9) was used on the selected rows. Fixing a sufficiently small positive t proves the claim.

### 4.2. From rows to a map on block subsets

We use the following form of linear matroid intersection. If two matrices have the same row set E and a largest subset independent in both has size k, then E can be partitioned as $E_1\cup E_2$ with
$\operatorname{rank}_1(E_1)+\operatorname{rank}_2(E_2)=k$.

Here is a proof. Take a maximum common independent set B. Outside B mark the sources that can be added in the first matrix and the sinks that can be added in the second. Put a directed edge from $x\in B$ to $y\notin B$ if exchanging x for y preserves independence in the first matrix, and an edge from y to x for such an exchange in the second. A shortest source-to-sink path would have the form $y_1,x_1,y_2,\ldots,x_{l-1},y_l$. Exchanging all displayed x for all displayed y increases the size by one. In the first matrix $y_1$ is outside the old span. For $i>1$, $y_i$ belongs to that span, has a nonzero coefficient on $x_{i-1}$, and has zero coefficients on $x_j$ for $j<i-1$ by absence of shortcuts. This triangular system gives independence. The reverse order gives the same conclusion in the second matrix. Hence no such path exists. For the reachable set R, the rows of $E\setminus R$ in the first matrix are spanned by $B\setminus R$, and those of R in the second are spanned by $B\cap R$, by the same exchange rule. This proves the assertion.

Apply it to the two column restrictions of W. We can divide its rows into two classes such that the first class has rank $o(N)$ on the complement of I and the second class has rank $o(N)$ on I. Their full ranks sum to at most $bN+o(N)$. Since W has rank $bN$, the intersection of the two full row spans has dimension $o(N)$. A split output block contributes at least one dimension to this intersection by indecomposability. These contributions are independent over different blocks since T is invertible. Only $o(N)$ output blocks can be split. Assign them arbitrarily, changing either wrong-side rank by at most $o(N)$. The rows on a full output block span all its coordinate functionals pulled back by T.

Writing $P_I$ for the diagonal block mask of I, this proves that for every I there exists an output subset $\pi(I)$ with

$$
                   \operatorname{rank}(T P_I-P_{\pi(I)} T)=o(N) .    \tag{11}
$$

All errors are uniform over subsets. This follows from the uniform marginal estimate in (9) and the fixed dimension b. In particular (11) holds simultaneously as a statement about the maximum of the errors, with no union bound over the subsets.

### 4.3. Stability of the Boolean operations

Identify block subsets with binary strings. The rank of the difference of two masks is b times their Hamming distance. By (11), rank subadditivity and invertibility, the map $\pi$ preserves weight up to $o(N)$ and preserves both binary addition and coordinatewise multiplication up to $o(N)$ Hamming errors for every pair of inputs. For multiplication insert the intermediate term $P_{\pi(I)}T P_J$. Also $\pi(\mathbf1)$ differs from $\mathbf1$ on $o(N)$ coordinates.

For an output bit function f under uniform independent inputs $x,y$, denote its addition failure probability by $\eta_f$. Their sum is $o(N)$. For the sign $g=(-1)^f$, the expectation of $g(x)g(y)g(x+y)$ is $\sum_v\widehat g(v)^3=1-2\eta_f$ with normalized Fourier coefficients. Since the squares sum to one, some linear character disagrees with g on at most $\eta_f$ of the inputs. Replacing all output bits this way produces a linear map L with average distance $o(N)$ to $\pi$. The bound is uniform in the input x. Indeed compare at $x+y$ and y, apply approximate addition for $\pi$, and average over y.

The linear map L therefore preserves multiplication up to $o(N)$ uniformly. A bit which is the parity of two or more inputs fails multiplication with probability at least $1/4$. The defect is the nonzero bilinear form $\sum_{i\ne j}x_i y_j$ on that parity's support. At least half the first inputs leave a nonzero linear form of the second input. Thus only $o(N)$ bits have this form. Only $o(N)$ bits can be zero since $L(\mathbf1)$ is close to $\mathbf1$. The remaining bits copy input coordinates. The mask of all missed coordinates has near-zero image, so weight preservation implies only $o(N)$ coordinates are missed. Changing $o(N)$ rows now gives a permutation. After permuting the output blocks, (11) holds with $\pi(I)=I$.

### 4.4. Recovering the linear map

Every submatrix of T on disjoint row-block and column-block sets now has rank $o(N)$. Choose a largest invertible minor of this kind, of order r, with scalar row and column index sets R and C. For any two different blocks i and j outside the blocks used by R or C, adjoining one row from i and one column from j cannot give a larger minor. The Schur complement therefore gives

$$
              T_{ij}=T_{i,C}(T_{R,C})^{-1}T_{R,j}.
$$

The right side is the corresponding part of a single matrix of rank at most r. After subtracting it, only diagonal blocks and the rows or columns of at most $2r$ exceptional blocks remain. The latter cost at most $4br$ in rank. This proves the block diagonal approximation, with the case $r=0$ immediate.

If T is symplectic and the approximating block diagonal matrix is B, then the rank of $B^{\mathsf T}\Omega B-\Omega$ is at most $2\operatorname{rank}(T-B)$ for the block form $\Omega$. Thus only $o(N)$ diagonal blocks violate symplecticity. Replacing these by identities proves Lemma 4.

## 5. From binary rank to the conjugation obstruction

A Clifford U as in (7) maps Pauli labels by an invertible symplectic transformation T with individual signs. Complex conjugation only changes Pauli signs. Expanding the trace in the orthogonal Pauli basis and discarding signs gives (8). By Lemma 4 the binary transformation is within rank $o(N)$ of a block permutation followed by local symplectic maps. Implement the latter by a Clifford $U_0$.

The residual Clifford $U_0^\dagger U$ has a symplectic map differing from the identity by rank $r=o(N)$. On its fixed label subspace it preserves each Pauli up to sign. Expand the residual Clifford itself in Paulis. Commuting or anticommuting with each such Pauli forces its expansion labels into a single affine coset of the symplectic orthogonal complement of the fixed subspace. There are at most $2^r$ labels. The squared coefficient sum is one by unitarity, so the absolute sum is at most $2^{r/2}$.

For a single block let

$$
         \gamma=\max_C
           \frac{\operatorname{Tr}(A C\bar A C^\dagger)}
                {\operatorname{Tr}A^2}.
$$

This number is strictly below one by Hilbert–Schmidt Cauchy–Schwarz, hypothesis 3 and finiteness modulo phases. For every term $U_0 W_z$ in the expansion of U, the ratio in (7) is at most $\gamma^N$ by product structure. The square root of the numerator is the Hilbert–Schmidt norm of $(A^{\otimes N})^{1/2} U(\bar A^{\otimes N})^{1/2}$. The triangle inequality thus bounds (7) by $2^r\gamma^N$, contradicting (7). This completes the proof of Proposition 3.

## 6. Entropy of a projector and its complex conjugate

Let P be a rank-r projector on m qubits, $d=2^m$, and $\rho=P/r$. Set $P_n=P^{\otimes n}$. Measuring $P_n$ against a stabilizer reference gives, by relative entropy data processing,

$$
                  R(\rho^{\otimes n})\ge-\log d_+(P_n).              \tag{12}
$$

If the full code attains $M(P)=\sqrt{r/d}$, then multiplicativity of M and conjugation invariance give
$R^\infty(\rho\otimes\bar\rho)\ge\log(d/r)$.
If all four conditions of Proposition 3 hold, (12) gives
$R^\infty(\rho)\ge\tfrac12\log(d/r)+\epsilon$.

### 6.1. A universal upper bound for the pair

We prove for every such P that

$$
                   R^\infty(\rho\otimes\bar\rho)\le\log(d/r).        \tag{13}
$$

The argument uses a purification in physical dimension d and auxiliary dimension r. If necessary pad the auxiliary register to a power of two, but form the following symmetric spaces only on the active $dr$-dimensional subspace.

For a vector z on physical and auxiliary registers let

$$
 a_c(z)=\min\left\{\sum_s\|v_s\|:
                   z=\sum_s |s\rangle\otimes v_s\right\}
$$

with s any physical stabilizer and arbitrary auxiliary vectors. A Pauli on all the qubits preserves $a_c$. If z is unit and its physical marginal is $\lambda$, then there is a stabilizer mixture $\omega$ such that

$$
                  -\operatorname{Tr}\lambda\log\omega
                              \le2\log a_c(z).                      \tag{14}
$$

To see this, identify z with a matrix X satisfying $XX^\dagger=\lambda$. Take a minimizing decomposition, put $p_s=\|v_s\|/a_c(z)$ for its nonzero terms, and write $X=AB$ where A has columns $\sqrt{p_s}s$ and B has the corresponding rows divided by $\sqrt{p_s}$. Then $\omega=AA^\dagger$ and
$\operatorname{Tr}X^\dagger\omega^{-1}X\le\|B\|_{\rm HS}^2=a_c(z)^2$
since $A^\dagger\omega^{-1}A$ is a projection with inverse taken on the support. Jensen gives (14). Mixing $\omega$ equally with the physical maximally mixed state adds at most $\log2$ to this upper bound and makes the log operator norm at most the log of twice the physical dimension.

Let x be any unit purification of $\rho$. On n blocks on each side start with normalized Bell pairs between corresponding $dr$-dimensional blocks. Average the vectors over permutations of whole blocks on one side. Equivalently this is the vectorization of the projector onto the symmetric subspace, divided by $(dr)^{n/2}$. Each summand factors as a normalized physical stabilizer and a normalized auxiliary vector. The squared norm of their average is $L_n/(dr)^n$, where $L_n=\binom{n+dr-1}{dr-1}$. Its inner product with $x^{\otimes n}\otimes\bar x^{\otimes n}$ is $(dr)^{-n/2}$ because $x^{\otimes n}$ is symmetric. The normalized average $z_n$ thus has

$$
        a_c(z_n)^2\le (dr)^n/L_n,\qquad
        |\langle x^{\otimes n}\otimes\bar x^{\otimes n},z_n\rangle|
                          =L_n^{-1/2}.                             \tag{15}
$$

The averaging is coherent. A classical mixture of the same Bell vectors would not give this norm argument.

### 6.2. Subexponential overlap suffices

Group the target as n copies of the pure line $x\otimes\bar x$, on a fixed number b of physical and auxiliary qubits combined. Let K count failures of its n commuting line tests. For fixed $0<\alpha<1/2$ choose $0<\beta<\alpha$ so that
$2(\alpha-\beta)\sqrt\beta>h(\beta)$, where h is binary entropy in nats. Set $l=\lfloor\beta n\rfloor$ and $j=\lfloor\alpha n\rfloor-l$. The following polynomial uses the first-kind Chebyshev polynomial $T_j$,

$$
  f(t)=\prod_{i=1}^l(1-t/i)
       \frac{T_j((n+l+1-2t)/(n-l-1))}
            {T_j((n+l+1)/(n-l-1))}.
$$

It equals one at zero. At positive integers through n its absolute value is at most $e^{-c_\alpha n}$ for large n. The first l values vanish, the remaining product is bounded by $\binom nl$, and the denominator is at least $\tfrac12\exp(2j\sqrt{(l+1)/n})$. The Pauli expansion of $f(K)$ uses at most $\exp(n[h(\alpha)+2b\alpha\log 2]+o(n))$ words by the degree bound. Its squared coefficient sum is at most one by the operator norm bound. Applying it to $z_n$ therefore multiplies $a_c^2$ by at most this word count. Normalization costs at most a factor $L_n$, polynomial for fixed d and r. The resulting unit vector is exponentially close, up to phase, to the target purification.

Use (14) and the regularized reference described there. The change in the logarithmic expectation on passing to the true target is $o(n)$ by trace-distance contraction and the $O(n)$ log norm bound. The physical target entropy is $2n\log r$. Subtracting this entropy gives

$$
  n^{-1}R((\rho\otimes\bar\rho)^{\otimes n})
       \le \log(dr)-2\log r+h(\alpha)+2b\alpha\log2+o(1).
$$

Take n to infinity and then $\alpha$ to zero, proving (13). Together with (12) this gives an exact pair value whenever the full code is maximizing.

## 7. Examples

### 7.1. A two-qubit compression fact

For a positive operator G on $j=1,2$ qubits one has
$d_+(G)\ge2^{-j/2}\|G\|_{\rm HS}$. This is the small-system alignment estimate of [Yu, Theorem 3](https://zenodo.org/records/24703201/files/Yu_2026_stabilizer_alignment_two_qubits.pdf#page=3). We include a check to specify the normalization. In one qubit write $G=cI+v\cdot\sigma$ with $c\ge\|v\|$ and put $a=\max_i|v_i|$. Then $(c+a)^2\ge c^2+\|v\|^2$.

For two qubits normalize $\operatorname{Tr}G^2=1$ and put $t=\operatorname{Tr}G\in[1,2]$. The uniform stabilizer lines form a [complex projective 3-design](https://arxiv.org/abs/1510.02767), so the three moments of $X=\langle s|G|s\rangle$ are $t/4,(t^2+1)/20,(t^3+3t+2\operatorname{Tr}G^3)/120$. If $X\le1/2$, the matrix of the quadratic form $\mathbb E[(1/2-X)(a+bX)^2]$ must be positive semidefinite. Its determinant, using $\operatorname{Tr}G^3\ge1/t$, is at most
$-(2-t)^2(2t^3-2t^2-7t+10)/(4800t)$.
The cubic at $t=1+x$ is $3-5x+4x^2+2x^3>0$ for $x\ge0$. Only the scalar case remains. The zero operator is immediate. Encoding any logical stabilizer into a code gives a physical stabilizer, so the bound also applies to every rank-two or rank-four stabilizer-code compression of an arbitrarily large positive operator, with its $d_+$ bounded by the original one.

### 7.2. The explicit three-qubit example

The seven Pauli words anticommute pairwise and $\sum a_j^2=1$. Thus P is a projection of rank four. A stabilizer has nonzero expectation on at most one of the seven words and can have expectation one on any designated one. Hence
$d_+(P)=(1+\max_j a_j)/2<1/\sqrt2$. By Section 7.1 every proper compression has normalized Hilbert–Schmidt norm at most this value. The identity gives $M(P)=1/\sqrt2$ strictly.

The labels of the seven words span the six-dimensional phase space. Their pairwise symplectic matrix has zeros on the diagonal and ones off the diagonal, of rank six over $\mathbb F_2$. No Clifford conjugate of P can be a tensor product across a nontrivial cut. If one factor were scalar its Pauli support could not span the full space. If neither were scalar, positivity and positive trace of the factors would give two independent commuting nonzero terms, one from each factor. There are no such terms in P.

The positive coefficients $a_j$ are distinct. Thus any Clifford taking $\bar P$ to P must send each $\bar\Gamma_j$ to the corresponding $\Gamma_j$ with its sign fixed. The ordered product of the seven words is an imaginary scalar times I, and the conjugate ordered product is its negative. A unitary cannot implement this correspondence.

Finally $p(0)=1/2$ and $p(\gamma_j)=a_j^2/2$ at the seven Pauli labels. The character labels identify with even subsets of the seven indices by recording which words anticommute with them. The transform on such a subset S equals $1-\sum_{j\in S}a_j^2$. The largest nontrivial absolute value is $q=1-203/728$. Every two-element subset has transform at least $1-213/728>q^2$. These pair vectors span the even-weight space and are indecomposable. Indeed the three edges of each triangle sum to zero and must lie on one side of a direct-sum partition. Intersecting triangles connect all edges. Adding nonzero vectors to this spanning family preserves indecomposability. This checks all four hypotheses and proves (1).

For this family one may also check the strict local bound without the general two-qubit estimate. A Pauli term anticommuting with a code check compresses to zero. If one of the seven labels is in the check space, its compression is a signed identity and all the other terms vanish. Otherwise the surviving terms are traceless, pairwise anticommuting logical Paulis. On j logical qubits there are at most $2j+1$ of them, by the rank of their alternating Gram matrix. The square of the normalized compression norm in that case is $(1+\sum_{\rm surviving} a_i^2)/4$. For every proper code $j\le2$, so this is strictly below $1/2$. For the explicit weights it is also no larger than $(1+a_7)^2/4$, as required for the quantitative bound.

### 7.3. Typical pure states

Let $A=|u\rangle\langle u|$ with u Haar distributed on d complex coordinates. For a stabilizer code of rank $r<d$, its compression gives $\|\Pi A\Pi\|_{\rm HS}=\langle u|\Pi|u\rangle$. We show that, with probability tending to one, all such expectations are less than $\sqrt{r/d}$. Represent u by a normalized standard complex Gaussian vector. The squared norm in the code is a sum of r independent unit-mean exponentials, and the full squared norm is a sum of d. The probability the full sum is below $0.9d$ is $e^{-\Omega(d)}$. Since $r\le d/2$, a code sum of at least $0.9\sqrt{rd}$ exceeds its mean by a fixed factor greater than one. Its upper-tail probability is $e^{-\Omega(\sqrt{rd})}$ by the exponential moment bound. There are at most $e^{O(m^2)}$ stabilizer codes by counting signed generators. The union bound proves hypothesis 1.

Product vectors across any fixed nontrivial cut have Haar measure zero, and the Clifford group is finite modulo phases. For each fixed Clifford C, invariance of the ray under C followed by conjugation is a proper real-algebraic condition. The condition cannot hold on all rays in dimension at least two, since an antilinear map fixing the lines of two independent basis vectors and their sum cannot also fix the line of their sum with relative phase i. Thus hypotheses 2 and 3 hold almost surely.

Pauli conjugation and rank one give
$\widehat p(v)=\operatorname{Tr}(AW_v A W_v)=|\langle u|W_v|u\rangle|^2$.
For each nonzero v the signed expectation has density proportional to $(1-x^2)^{d/2-1}$ on $[-1,1]$, since the two eigenspaces have equal dimension. The density is at most $C\sqrt d\,e^{-c d x^2}$ for $d\ge4$, as follows by integrating the unnormalized density on $[-1/\sqrt d,1/\sqrt d]$. A union bound gives $q\le C_0(\log d)/d$ with probability tending to one for sufficiently large $C_0$. The expected fraction of signed expectations of modulus at most $C_0(\log d)/d$ is $O((\log d)/\sqrt d)$. Hence by Markov, with probability tending to one, more than three quarters of **all** labels have transform greater than $q^2$. Such a set spans and is indecomposable, since two proper binary subspaces cover at most three quarters of V. This verifies hypothesis 4 and proves (2).

## 8. Quantitative version and a rational margin

The argument can be run at finite size. This section supplies an independent way to check the order of all losses. Write $b=2m$, $h=|\mathcal H|$, $\Delta=\min_{v\in\mathcal H}|\widehat p(v)|-q^2>0$, and choose $0<\lambda,\gamma<1$ bounding the strict factors in Sections 3.2 and 5 from above. Put

$$
 K_0=\frac{8b^2(h+4)}{\Delta^2},\qquad
 K_1=450(1+4b)(1+b)K_0.
$$

One valid choice in (3) is

$$
 \epsilon=\frac{-\log\gamma}
   {2(1+K_1\log2)(1+b\log2/(-\log\lambda))}.                       \tag{16}
$$

**Rank accounting.** Denote minus the logarithm of the left side of (8) by L. Each relative entropy used in Section 4.1 is at most $2L$. For k selected rows, the total deficit from $ck$ in (9) is at most $2\sqrt{hkL}$ by Pinsker and Cauchy–Schwarz, since no marginal occurs more than h times. Taking $t=\Delta/8$ in (10) gives

$$
 2L\ge \tfrac{3}{32}k\Delta^2-\tfrac14\Delta\sqrt{hkL}
       \ge \tfrac1{16}k\Delta^2-\tfrac12 h L.
$$

The common rank is thus at most $K_0 L$ including the $b^2$ extraction loss. Section 4.2 loses at most an additional b ranks per split block. The error rank in (11) is bounded by $r=(1+b)K_0 L$. Put $\delta=r/b$. Both Boolean operation errors are at most $3\delta$ in Hamming distance, and weight error is at most $\delta$. The linear correction has average error at most $3\delta$ and uniform error at most $9\delta$. Its multiplication defect is at most $30\delta$. At most $120\delta$ rows read two or more bits, and at most $10\delta$ rows are zero, by evaluating at the all-ones mask. A mask of positions missed by the remaining single-bit rows has image of weight at most $130\delta$, hence misses at most $140\delta$ positions by the weight bound for the linear correction. Keep one row per represented coordinate and replace the others by the missing coordinates. This changes at most $140\delta$ rows. The resulting permutation differs from the original set map by at most $149\delta$ for every mask. Its use in (11) costs at most $150r$ in rank. The minor argument loses a factor $1+4b$. For a rank-t approximation by a block diagonal B, the discrepancy $B^{\mathsf T}\Omega B-\Omega$ has rank at most $2t$. On the kernel in each block, B is injective and preserves pairings. Indeed $Bv=0$ on this kernel would give $\Omega v=0$. Extend the isometry on each kernel to a symplectic automorphism of its block by extending matched bases of symplectic pairs and the radical to full symplectic bases. The total additional rank cost is at most the sum of the kernel codimensions, hence at most $2t$. The symplectic correction therefore loses a factor at most three. This gives rank error at most $K_1 L$.

If $L_U$ denotes minus the logarithm of the ratio in (7), then $L\le L_U$ and
$e^{-L_U}\le 2^{K_1L_U}\gamma^N$. A zero ratio needs no estimate. For a stabilizer on $n=2N$ blocks write $E=-\log(\langle s|A^{\otimes n}|s\rangle/M(A)^n)$. There are at most $E/(-\log\lambda)$ partial drops. If S collects all full drops, $N-|S|$ is at most the number of partial drops, by binary rank accounting. The balanced cut thus has at most $bE/(-\log\lambda)$ frozen qubits per side. The Bell expansion gives some U with $L_U\le E(1+b\log2/(-\log\lambda))$. These estimates prove (16) for all even lengths. Taking the tensor square proves the same bound at odd lengths.

**A concrete margin in Theorem 1.** Here $b=6$ and the 21 pair labels are exactly $\mathcal H$, since a four-element subset already has transform less than $q^2$. We may take

$$
 \lambda=\max\left\{\frac{1+a_7}{\sqrt2},
                        \sqrt{1-a_1^2/4}\right\},\qquad
 \gamma=1-(a_7-a_6)^2/2 .
$$

The first option in $\lambda$ bounds all proper code losses. For any nontrivial Clifford splitting take the normalized Pauli expansion of P as a matrix across the splitting. This has the same singular values as the normalized Hilbert–Schmidt flattening, by local orthonormal changes of basis. At least one nonzero Pauli term meets both sides, since the labels span and mutually anticommute. With the identity this entry gives a two-by-two minor of modulus at least $a_1/2$. The two single-side entries cannot both be present. Thus the product of the top two singular values is at least $a_1/2$. The sum of their squares is at most one, giving the second option. For $\gamma$, the coefficient lists off the identity are signed permutations with possibly different supports. Distinct supports lose at least two entries of modulus $a_1$ in the squared difference of the unnormalized lists. If supports agree, a nontrivial permutation changes at least two coefficients by at least $a_7-a_6$ each, and a pure sign change has an even larger cost. The normalized lists divide all entries, including the identity, by $\sqrt2$. The identity correspondence with signs fixed is excluded in Section 7.2. This proves the displayed bound by the squared distance formula.

For instance $\Delta>9/50$, $K_1<2\cdot10^{10}$, $-\log\lambda>1/100$ and $-\log\gamma>10^{-6}$ follow by squaring positive quantities and using $-\log x\ge1-x$. With $\log2<1$ these rational bounds alone give $\epsilon>10^{-20}$ in natural units. This very small number is a certificate of strictness, with no claim of numerical sharpness.

## 9. Varying the proportion of conjugate blocks

Let P satisfy the four hypotheses of Proposition 3 and have rank r, and put $\rho=P/r$. Use the constants of (16). For every $k,l\ge0$,

$$
 d_+(P^{\otimes k}\otimes\bar P^{\otimes l})
        \le M(P)^{k+l}\exp(-\epsilon |k-l|).                        \tag{17}
$$

Indeed the deletion argument is unchanged. A block and its conjugate have the same compression losses and the same probability p on binary Pauli labels. Upon obtaining a balanced Bell cut for even $k+l$, the two halves may each have a different list of orientations, but all squared label distributions are identical. Thus the rank bound from Section 8 applies with the same constant. The local permutation now matches blocks on the two sides. A match of opposite orientations contributes a normalized overlap at most one, while a match of identical orientations contributes at most $\gamma$, because Bell contraction conjugates one side. At least $|k-l|/2$ matches have identical orientations. The proof of (16) therefore applies with N in the final factor $\gamma^N$ replaced by $|k-l|/2$. All prior rank and logarithmic error bounds depend only on the losses and do not grow with N. For odd $k+l$ take a tensor square.

Set $c=\tfrac12\log(d/r)$ and $b=R^\infty(\rho)-c>0$. For $x=k/(k+l)$ define

$$
 G(x)=\frac{R^\infty(\rho^{\otimes k}\otimes\bar\rho^{\otimes l})}{k+l}.
$$

This is well-defined on rational points by homogeneity on powers. Then

$$
       c+\epsilon |2x-1|\ \le\ G(x)\ \le\ c+b|2x-1| .              \tag{18}
$$

The lower bound is (17) on every repeated word and the support measurement. For the upper bound pair off opposite orientations at their exact cost $2c$ and use the individual regularized cost on the remainder. Subadditivity of $R^\infty$ gives convexity on rational points. Partial trace on an extra block and subadditivity upon adding a block bound changes under single-block replacement by $R^\infty(\rho)$, by comparing either word to the common shorter word. This gives a Lipschitz extension to the entire unit interval. Complex conjugation gives $G(x)=G(1-x)$. Thus the balanced mixture is the unique minimizer. The right derivative at $1/2$ is at least $2\epsilon$ and the left derivative is at most $-2\epsilon$. In particular the cost is not differentiable there.

The same curve describes long lists with only a single optimization of the relative entropy. For $k_N+l_N=N$ and $k_N/N\to x$,

$$
       \frac1N R(\rho^{\otimes k_N}\otimes\bar\rho^{\otimes l_N})
                      \longrightarrow G(x).
$$

For a fixed rational ratio this follows from the definition of regularization along multiples of its denominator, with bounded remainders handled by subadditivity and partial trace. Replacing one block changes the unregularized value by at most $R(\rho)$. Approximation by rationals proves the assertion. This conclusion assumes no independence of the reference state.

### 9.1. Which seven-term projectors admit a perfect pairing?

There is a useful refinement of Lemma 4 when T is symplectic. In hypothesis 4 replace indecomposability by connectivity of the graph on $\mathcal H$ joining symplectically nonorthogonal labels. The only change is the count of split output blocks in Section 4.2. Form the matrix of pairings between the two row classes. The input coordinates in I contribute rank at most the second class's wrong-side rank, and the complementary coordinates contribute at most the first class's wrong-side rank. By symplecticity, the same pairing matrix calculated on the original output labels is block diagonal up to row and column permutations. Each split block contributes rank at least one by connectivity. This gives exactly the previous bound. When using ordinary row vectors for the functionals, the pairing on rows is the inverse symplectic form, still an orthogonal sum across input blocks.

Now let $a\in\mathbb R^7$ have unit Euclidean norm and $\max |a_i|<\sqrt2-1$. Set $P_a=(I+\sum_i a_i\Gamma_i)/2$, $\rho_a=P_a/4$. Then

$$
 R^\infty(\rho_a)=\tfrac12\log2
 \quad\Longleftrightarrow\quad
 \text{some }a_i=0\text{ or some }|a_i|=|a_j|\ (i\ne j).            \tag{19}
$$

In every other case (18) holds with a strictly positive coefficient depending on a. To check this, the proper compressions are strictly suboptimal by Section 7.1. For distinct nonzero moduli the support spans and excludes product factorizations as before. The conjugation obstruction is unchanged since each coefficient must be matched at its own position with its sign fixed.

For the Fourier condition, order the squared moduli $w_1\le\cdots\le w_7$ and put $s=w_1+w_2$. Then $q=1-s$, $s>1-5(\sqrt2-1)^2>7/50$ and $s\le2/7$. Since
$3s/2-s^2>(\sqrt2-1)^2$ on this interval, every star edge $\{1,j\}$ has
$w_1+w_j\le s/2+w_7<2s-s^2$. Its bias is strictly above $q^2$. These six edges span the even-weight space and pair nontrivially with each other under the symplectic form. In the even-subset representation that form is the dot product modulo two, as follows from the Gram matrix of the seven labels. Every other nonzero vector pairs nontrivially with at least one of the six, giving the required connectivity.

Finally, an arbitrary permutation of the seven labels lifts to a Clifford with signs, since it respects the only linear relation and preserves the alternating form. By conjugation with Paulis one can prescribe any even change of signs, because the commutation patterns run through all even subsets. To send $\bar P_a$ to $P_a$ the prescribed signs and the permutation must account for a reversal of the imaginary ordered product. If some weight is zero, adjust the unused sign. If two nonzero moduli coincide, transpose that pair and adjust both signs if needed. These operations realize the required reversal. Thus precisely on the specified loci the state is Clifford equivalent to its conjugate. The exact paired cost then forces the individual value in (19). This proves the equivalence.

## 10. Twelve qubits suffice

We make Theorem 2 effective in a fixed dimension. For **m = 12**, the probability of the asserted strict regularized gap is greater than $0.12$ under Haar measure. In particular the result does not require passage to an unbounded number of qubits before fixing the single-copy input.

Put $d=4096$. The number of stabilizer codes of rank $r=2^j$ is

$$
      N_j=2^c\prod_{i=0}^{c-1}
                \frac{2^{24-i}-2^i}{2^c-2^i},\qquad c=12-j.
$$

Indeed choose an ordered independent isotropic list by extending inside the orthogonal complement of its span and excluding that span. Divide by the number of ordered bases and include the $2^c$ possible signs. The weight in a fixed code has distribution $\operatorname{Beta}(r,d-r)$. Its upper tail at $\sqrt{r/d}$ is the lower tail through $r-1$ of $\operatorname{Bin}(d-1,\sqrt{r/d})$, by the integer beta integral. Set $x_j=\lfloor\sqrt{rd}\rfloor/d$. The smaller success parameter gives a larger lower tail, and its point masses are nondecreasing up to $r-1$ since $dx_j\ge r$. The union bound for failure of hypothesis 1 is therefore at most

$$
       \sum_{j=0}^{11}N_j\, r\binom{4095}{r-1}
                 x_j^{r-1}(1-x_j)^{4096-r}<0.291.                  \tag{20}
$$

The $j=0$ term is less than $2901/10000$, and each other term is less than $10^{-6}$. Hypotheses 2 and 3 fail on sets of measure zero as before.

Let $X_v=\langle u|W_v|u\rangle$ at nonzero labels. Write $p_0=34/d$ and
$c_D=\Gamma((D+1)/2)/(\sqrt\pi\,\Gamma(D/2))$. Each $X_v$ has density $c_d(1-x^2)^{d/2-1}$ on $[-1,1]$. A union bound, integrating with the factor $x/\sqrt{p_0}\ge1$ on the positive tail, gives

$$
 \Pr(q>p_0)\le\frac{2(d^2-1)c_d}{d\sqrt{p_0}}
                    (1-p_0)^{d/2}<0.089.                           \tag{21}
$$

Let B be the fraction of nonzero labels with $|X_v|\le p_0$ and $\mu=\mathbb EB$. For $a=d/2-1$,

$$
 0.403<2p_0c_d(1-ap_0^2/3)\le\mu
 \le 2p_0c_d(1-ap_0^2/3+a(a-1)p_0^4/10)<0.405.
$$

These are the first and second degree Taylor bounds in $x^2$. To control the variance one must account for dependence of different Pauli readings. Fix distinct nonzero labels v and w and condition on $X_v=x$ with $|x|\le p_0$. The two normalized components in the eigenspaces of $W_v$ are independent Haar unit vectors, denoted $u_+$ and $u_-$.

* If the observables anticommute, identify their action with $Z,X$ on the first qubit. Then $X_w=\sqrt{1-x^2}\,\Re\langle u_+,u_-\rangle$. The conditional density is bounded by $c_{d-1}/\sqrt{1-x^2}$ by the first real coordinate law on the sphere in $\mathbb R^d$.
* If they commute, both restrictions of $W_w$ have equally many positive and negative eigenvalues. Thus $X_w$ is a sum of two independent readings in dimension $d/2$ scaled by $(1+x)/2,(1-x)/2$. By Cauchy–Schwarz on the convolution its density is bounded by $2c_{d/2}^2/(c_{d-2}\sqrt{1-x^2})$, using the integral of the squared density.

In both cases the conditional small-interval probability is at most

$$
          \frac{2p_0}{\sqrt{1-p_0^2}}
              \sqrt{\frac{d}{2\pi}}\sqrt{\frac d{d-3}}<0.425.
$$

Here $\sqrt{(D-1)/(2\pi)}\le c_D\le\sqrt{D/(2\pi)}$ follows by log convexity of the gamma function and its recurrence. It follows that
$\operatorname{Var} B\le\mu(0.425-\mu)+1/(d^2-1)<0.009$.
The one-sided second moment inequality gives
$\Pr(B\ge0.4999)<1/2$, since $(0.4999-0.405)^2>0.009$.

When $q\le p_0$ and $B<0.4999$, more than $d^2/2$ of the labels satisfy $|\widehat p(v)|=X_v^2>q^2$. This already suffices for hypothesis 4. A proper subspace has at most $d^2/2$ points. If a spanning set of nonzero vectors decomposes into two parts with disjoint spans except at zero, the dimensions of the spans sum to 24. Their union contains at most $2^{23}$ nonzero vectors, with the maximum at dimensions 1 and 23. This proves the required indecomposability. Adding the three failure bounds gives a success probability greater than $1-0.291-0.089-1/2=0.12$.

All numerical inequalities here can be verified by integer operations. In (20) use the displayed rational $x_j$. In (21) and in the two Taylor bounds use $c_d=(d/2)\binom{d}{d/2}/2^d$ and square the positive sides of (21). For the common conditional bound one may replace $\pi$ by $3.14$ before squaring.

## 11. Scope

The argument gives the exact paired value but only a lower bound on the individual cost. Equation (16) certifies strictness at fixed dimension. It does not imply that the gap in Theorem 2 remains bounded below as the dimension grows. A pure example already exists on twelve qubits, whereas the explicit three-qubit counterexample is mixed. The construction makes no claim of a failure for a three-qubit pure factor. The comparison concerns regularized relative entropy, with no implication here for the optimal number of nonorthogonal stabilizer columns.

## Research disclosure

This review draft was developed with OpenAI Codex for mathematical derivation, exposition and computational checks. It has not undergone independent human peer review or formal verification. No priority claim is made.
