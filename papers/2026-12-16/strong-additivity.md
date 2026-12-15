# Strong additivity of regularized relative entropy of magic with a pure factor of up to four qubits

*Research manuscript · Version 1.0 · 16 December 2026*

## Abstract

Let $u$ be a pure state on at most four qubits and let $v$ be any density operator on finitely many qubits. We prove that the regularized relative entropy of magic of $u\otimes v$ equals the sum of the two regularized values, allowing entangled stabilizer references across all systems and copies. We obtain a uniform bound for correlated systems with small mean local infidelity, independent of the dimension of the residual register. The entire success exponent under a stabilizer extent budget for a pure line tensored with a fixed subspace is the infimal convolution of the individual exponents. The proof identifies the penalized exponent by complex interpolation, with an $O(\log N)$ error in total log cost uniform over the penalty parameter for $N$ qubits. We give a conditional Bloch vector proof of the known two-qubit minimum stabilizer fidelity and determine the three-qubit minimum with its equality cases. A four-qubit lower bound above $1/4$ gives strong multiplicativity of stabilizer fidelity and extent and excludes entangled optimal columns across the indicated cut. These bounds also disprove tensor-power maximality of the body-diagonal state from three qubits onward.

## 1. Statements and conventions

All logarithms are natural. Pure stabilizers on $m$ qubits are unit vectors stabilized by a maximal group of commuting signed Pauli observables. Global phases can be chosen freely. Write $\mathcal S_m$ for their lines and $\mathcal M_m$ for the convex hull of their unit trace projectors. For vectors of arbitrary norm set

$$
 D(x)=\max_{s\in\mathcal S_m}|\langle s,x\rangle|,\qquad
 a(x)=\min_{x=\sum_s c_s s}\sum_s |c_s|,\qquad
 \xi(x)=a(x)^2 .
$$

The norms $D$ and $a$ are dual by polarity of the absolutely convex hull of the stabilizers. For a unit vector $x$, $F(x)=D(x)^2$ denotes stabilizer fidelity. The columns in an expansion may be mutually nonorthogonal. No count of the columns occurs in $\xi$.

For a density operator $v$ on $m$ qubits let $\mathcal R(v)$ be its minimum Umegaki relative entropy to $\mathcal M_m$, and $\mathcal R^\infty(v)=\inf_{j\ge1}\mathcal R(v^{\otimes j})/j$. In particular, for a pure state $x$ we have

$$
 \mathcal R(x)=\min_{\omega\in\mathcal M_m}
             -\langle x,(\log\omega)x\rangle,\qquad
 \mathcal R^\infty(x)=\inf_{j\ge1} j^{-1}\mathcal R(x^{\otimes j}).
$$

The cost is infinite when the target lies outside the support of the reference. The infimum is a limit by subadditivity. For a nonzero orthogonal projection $P$ on $b$ qubits let

$$
 \begin{aligned}
 S_n(P,R)&=\max_{\|x\|=1,\ \xi(x)\le e^{nR}}\|P^{\otimes n}x\|^2,\\
 E_P(R)&=\lim_{n\to\infty}-n^{-1}\log S_n(P,R),\qquad
 c_P=\inf\{R\ge0:E_P(R)=0\}.
 \end{aligned}
$$

For a pure state we use the same letter for its line projection in subscripts and products with projections. Each copy must pass. Inputs may be entangled across copies.

**Theorem 1 (pure factor and arbitrary remainder).** If $u$ is a unit vector on at most four qubits, then for every fixed nonzero projection $P$ on any finite number of qubits and every $R\ge0$,

$$
 \begin{aligned}
 E_{u\otimes P}(R)&=\min_{0\le s\le R}
                       \{E_u(s)+E_P(R-s)\},\\
 c_{u\otimes P}&=\mathcal R^\infty(u)+c_P .
 \end{aligned} \tag{1}
$$

For every density operator $v$ on any finite qubit register we have

$$
        \mathcal R^\infty(u\otimes v)
         =\mathcal R^\infty(u)+\mathcal R^\infty(v).                 \tag{2}
$$

For arbitrary $P$, the threshold is the regularized minimum of $\mathcal R$ over **pure** vectors in the image of the repeated projection. Below threshold the success probability is exponentially small. Above threshold an exponentially small failure probability is possible.

The finite-dimensional input is of independent interest. Put $f_j=\min_{\|x\|=1}F(x)$ on $j$ qubits.

**Theorem 2 (small systems).** One has

$$
 f_1=\frac{1+1/\sqrt3}{2},\qquad f_2=\frac{2+\sqrt3}{6},\qquad
 f_3=\frac5{12},\qquad f_4\ge\frac5{24}\left(1+\frac1{\sqrt{17}}\right)>\frac14.
                                                                    \tag{3}
$$

The two-qubit minimizers form the Clifford orbit of a product of two single-qubit minimizers. The three-qubit minimizers form the Clifford orbit of
$(-1+2i,1,1,1,1,1,1,1)/\sqrt{12}$.
For $u$ as in Theorem 1 and any state vector $v$,

$$
 D(u\otimes v)=D(u)D(v),\qquad a(u\otimes v)=a(u)a(v).               \tag{4}
$$

Every maximizing stabilizer for the first equality is a product across this cut, as is every nonzero column in every optimal expansion for the second equality.

The argument builds on the alignment method of [Bravyi, Browne, Calpin, Campbell, Gosset and Howard, Proposition 1 and Section 6](https://arxiv.org/pdf/1808.00128#page=37), which gives extent multiplicativity for products of blocks of at most three qubits. The value of $f_2$ and its full orbit of 640 minimizers were established by [Shen, Yin and Zhang, arXiv:2611.08586v1, Appendix D](https://arxiv.org/pdf/2611.08586v1#page=7). Our proof of that result gives the conditional bound (8), used below for three qubits. The two-qubit Clifford eigenstate catalog of [Erew and Goldstein, Table 3](https://arxiv.org/pdf/2512.19657v2#page=71) and its discussion of a global optimum for second-order stabilizer Rényi entropy concern distinct extremal questions. We minimize squared stabilizer overlap over the full unit sphere. The three-qubit fiducial in (3) is a standard representative of the [Hoggar lines](https://arxiv.org/pdf/1605.01426). For a different extension involving alignment of positive operators on two qubits and boundary Rényi quantities, see [Yu, Zenodo 10.5281/zenodo.24703201](https://zenodo.org/records/24703201). The one-copy relative entropy has its own additivity conditions and counterexamples, as in [Rubboli, Takagi and Tomamichel](https://arxiv.org/abs/2307.08258) and [The relative entropy of magic and its nonadditivity](https://arxiv.org/abs/2605.22392). Equation (2) takes arbitrarily many copies of each whole target.

## 2. Minimum fidelities in small dimensions

### 2.1. A conditional Bloch vector inequality

Let $t$ be the largest absolute expectation of a nonidentity Pauli on a pure $j$-qubit state. Purity gives a sum of squared nonidentity expectations equal to $2^j-1$. Hence $t\ge1/\sqrt{2^j+1}$. Measure a maximizing Pauli with the favorable sign and decode its positive eigenspace. The pure conditional state $x_+$ is on $j-1$ qubits, and

$$
 F(x)\ge\frac{1+t}{2}F(x_+),\qquad
 f_j\ge\frac{1+1/\sqrt{2^j+1}}{2} f_{j-1},\quad f_0=1 .            \tag{5}
$$

This is the elementary reduction in [Bravyi et al., Lemma 11](https://arxiv.org/pdf/1808.00128#page=42). For a single qubit the bound is an equality at the body diagonals of the Bloch cube.

Now take $j=2$. By a Clifford change of coordinates the maximizing signed Pauli may be taken to be $Z\otimes I$. The case $t=1$ is immediate from (5). Otherwise let $u,v\in\mathbb R^3$ be the unit Bloch vectors conditional on the two outcomes. For $i=1,2,3$ set

$$
 z_i=(1+t)|u_i|,\qquad w_i=(1-t)|v_i|.
$$

The expectations of $I\otimes\sigma_i$ and $Z\otimes\sigma_i$ are the half sum and half difference of the corresponding signed components. Both are bounded in modulus by $t$. Consequently

$$
 z_i+w_i\le 2t,\qquad \sum_i z_i^2=(1+t)^2,\qquad
 \sum_i w_i^2=(1-t)^2,\qquad \sum_i z_i\le1+3t .                   \tag{6}
$$

The last inequality follows by squaring $w_i\le2t-z_i$ and summing. Also

$$
 F(x)\ge\frac{1+t+\max_i z_i}{4}.                                  \tag{7}
$$

First, $t\ge1/2$. If $t<1/2$, each $|u_i|\le2t/(1+t)<2/3$, so each $|u_i|>1/3$ by the unit length constraint. But squaring the first bound in (6) and summing yields

$$
 \sum_i |u_iv_i|\le\frac{5t^2-1}{1-t^2}<\frac13.
$$

This contradicts $\sum_i|v_i|\ge1$.

For $1/2\le t\le1/\sqrt3$, write $S=1+3t$ and $M=\max z_i$. We have $M\ge(1+t)/\sqrt3\ge S/3$. If $2M\le S$, the largest sum of squares with this cap and total at most $S$ is attained by filling two coordinates to $M$ and the third to $S-2M$. If $2M>S$, the sum of squares is at most $MS<2M^2$. Thus

$$
 (1+t)^2\le 2M^2+(S-2M)^2,\qquad
 M\ge\frac{1+3t+\sqrt{1-3t^2}}3 .
$$

Together with (7) this gives

$$
 F(x)\ge g(t):=\frac{4+6t+\sqrt{1-3t^2}}{12},
                \qquad 1/2\le t\le1/\sqrt3 .                      \tag{8}
$$

The function is strictly concave, with endpoint values $5/8$ and $(2+\sqrt3)/6$. For $t\ge1/\sqrt3$, (5) gives at least the latter quantity. The product of two single-qubit minimizers attains it. Indeed a product stabilizer has the desired bound and a maximally entangled two-qubit stabilizer has overlap squared at most $1/2$ with any product. These are the only two possibilities by the one-qubit reduced stabilizer projector.

### 2.2. Equality on two qubits

Equality forces $t=1/\sqrt3$ and $|u_i|=1/\sqrt3$ for all i. Then $2t-z_i=(1-t)/\sqrt3$, so (6) and the length constraint give the same moduli for v. A Pauli controlled by the measured bit can change any two signs of v without affecting u. Thus one can assume either $u=v$ or $u=-v$. The maximal nonidentity Pauli expectation is Clifford invariant.

In the first case the state is a product. Each factor must attain the minimum single-qubit fidelity, by the product lower bound. In the second case the conditional pure states $|u\rangle,|v\rangle$ are orthogonal. Write $c_i=\langle u|\sigma_i|v\rangle$. Then $|c_i|^2=2/3$ and $\sum c_i^2=0$, the latter by $\sum_i\sigma_i\otimes\sigma_i=2\,{\rm SWAP}-I$. Hence the arguments of the $c_i$ modulo $\pi$ are equally spaced by $\pi/3$. Up to a common phase and signs, the expectations with $X$ or $Y$ on the first bit are $\sqrt{1-t^2}$ times their real or imaginary parts. Modulo $\pi/2$ the three arguments are spaced by $\pi/6$, so one is within $\pi/12$ of an axis. The corresponding expectation has modulus at least $(2/3)\cos(\pi/12)>1/\sqrt3$, a contradiction. Single-qubit Clifford rotations are transitive on the body diagonals. This proves the equality statement.

### 2.3. Three and four qubits

Let $t$ now refer to three qubits. If $t\ge17/50$, then (5) and the two-qubit result give

$$
 F(x)\ge\frac{67}{100}\frac{2+\sqrt3}{6}>\frac5{12}.
$$

If $1/3\le t\le17/50$, every nontrivial logical Pauli expectation on $x_+$ has modulus at most $2t/(1+t)$. Indeed its numerator is a sum of two nonidentity Pauli expectations on x. The maximum $s$ on $x_+$ therefore lies in $[1/2,34/67]$. On this interval $g$ in (8) is increasing, since $34/67<2/\sqrt{13}$. It follows that

$$
 F(x)\ge\frac{1+t}{2}\cdot\frac58\ge\frac5{12}.
$$

Equality requires $t=1/3$. By purity this is equivalent to every nonidentity Pauli having expectation of modulus $1/3$. Conversely this condition bounds every stabilizer overlap squared by $(1+7/3)/8=5/12$ upon expanding a stabilizer projector. The vector in (3) has these expectations. For a pure phase or a pure translation the unnormalized expectation has modulus 4, and for a mixed label $(a,b)$ it is $|(\bar\lambda-1)+(-1)^{a\cdot b}(\lambda-1)|=4$ with $\lambda=-1+2i$. The squared norm is 12. Applying (5) once more proves the asserted four-qubit bound.

### 2.4. The three-qubit orbit

Here are details of the equality classification without a classification theorem for symmetric informationally complete measurements. Send a maximizing stabilizer to the zero word by a Clifford. The seven nontrivial diagonal expectations then all equal $1/3$, since each is at most $1/3$ and their sum is $7/3$. The computational amplitudes, scaled by $\sqrt{12}$ and denoted $h_x$, have moduli $\sqrt5$ at zero and 1 elsewhere.

For a nonzero translation a the eight sums
$\sum_x\bar h_x h_{x+a}(-1)^{b\cdot x}$ have modulus 4. Choose representatives of the four pairs $\{x,x+a\}$ in a linear complement to a. For $b\cdot a=0$ these sums are twice the Walsh transform of the four real parts. For $b\cdot a=1$ they are twice $i$ times the transform of the imaginary parts, up to sign. In each case all four characters of the complement occur. Inversion shows that every pair product has integer real and imaginary parts, and the sum of squares of the four real parts is 4, as is the sum of squares of the four imaginary parts.

Fixing a global phase, all nonzero-word amplitudes are fourth roots of unity and $h_0$ is a Gaussian integer of norm 5. Another common fourth root makes $h_0=-1\pm2i$. If $h_a$ is real, the special pair uses the entire imaginary square sum, so all other pairs have real product. If $h_a$ is imaginary, they all have imaginary product. Thus the real-versus-imaginary bit of $h_x$, set to zero at the origin, is linear over $\mathbb F_2$. Remove it by single-qubit phase gates. All $h_x$ away from zero are now signs.

In the transform of the four real parts, the entries before transformation are signs, the special one being $-h_a$. A length-four sign vector with Walsh coefficients all of modulus 2 has sign product $-1$, as follows already from its sum. Hence $\prod_{x\ne0}h_x=1$. The sign function extended by $+1$ at zero is a quadratic phase, since its cubic Boolean coefficient is the parity of the negative signs. Remove it by $Z$ and controlled-$Z$. Finally $H^{\otimes3}$ interchanges the two choices of sign of the imaginary part up to global phase, since $(\lambda+7)/(\lambda-1)=\bar\lambda$. This proves the claim.

## 3. Strong multiplicativity and the role of dimension

### 3.1. Contracting one side of a stabilizer

A bipartite pure stabilizer has the form

$$
 s=2^{-j/2}\sum_{z\in\mathbb F_2^j}
             C_A|z,0\rangle\otimes C_B|z,0\rangle                  \tag{9}
$$

for local Cliffords $C_A,C_B$ and some $j\ge0$. To see this, first decode the local stabilizer subgroups to fixed zero ancillas. The two reduced states on the remaining qubits are maximally mixed by the Pauli expansion, so the numbers of remaining qubits coincide. The remaining stabilizer label space has zero kernel under projection onto either local phase space. It is the graph of an invertible symplectic map, by commutativity. A change of local symplectic coordinates and adjustment of the signs by a Pauli give the Bell stabilizers. The coordinate changes are Clifford operations, as may also be seen by successively sending a symplectic pair to $Z_1,X_1$ and reducing the orthogonal complement.

Let $x$ be on side A and let $z$ now denote the $j$-qubit vector obtained by applying $C_A^\dagger$ and contracting the zero ancillas. Encoding a stabilizer gives a stabilizer, so $D_j(z)\le D(x)$. By duality,

$$
             a_j(z)\le\|z\|/\sqrt{f_j}\le D_j(z)/f_j.
$$

Complex conjugation preserves the stabilizer dictionary. Therefore

$$
      a_B((\langle x|\otimes I)s)
       \le 2^{-j/2} a_j(\bar z)
       \le\frac{2^{-j/2}}{f_j}D(x).                                \tag{10}
$$

For $1\le j\le4$ the last factor multiplying $D(x)$ is strictly less than one by (3). If side A contains at most four qubits, taking the inner product with any nonzero y on B proves strict loss for every entangled s, relative to $D(x)D(y)$ for nonzero x. Product stabilizers attain this bound. This proves the first part of (4).

For the second part, choose unit dual witnesses for the two atomic norms. Their tensor product has dual norm one by the first part. Pairing it with the product target proves the lower bound, and the product expansion gives the reverse bound. Any nonzero entangled column in an optimal expansion would give strict loss in the pairing by (10). This proves Theorem 2.

### 3.2. A dimension criterion

For a positive integer m, the following three conditions are equivalent.

1. $f_j\ge2^{-j/2}$ for every $1\le j\le m$.
2. $D$ is multiplicative for all product vectors with one factor on at most m qubits and the other on arbitrarily many qubits.
3. The same assertion holds for $a$.

The implications from 1 to 2 to 3 were just proved with non-strict inequalities. If $f_j<2^{-j/2}$ for a minimizer w, the overlap of $w\otimes\bar w$ with j Bell pairs already contradicts 2. Here is a direct proof of the converse for 3, using the generic-witness obstruction of [Heimendahl, Montealegre-Mora, Vallentin and Gross](https://arxiv.org/abs/2007.04363).

For the unit minimizer, $a(w)=1/\sqrt{f_j}$ by the dual norm upper bound and pairing with w. When $f_j<2^{-j/2}$ choose a nearby unit x with $a(x)>2^{j/4}$ outside the finitely many proper spans of subsets of the stabilizer dictionary. Every expansion of x then spans the full space. Let $y$ be an optimal witness with $D(y)=1$ and $\langle y,x\rangle=a(x)$. If $a(x\otimes\bar x)=a(x)^2$, the product of an optimal expansion with its conjugate is optimal. Every optimal global dual witness, phased to pair positively, must have the same pairings on all active product columns as $y\otimes\bar y$, by equality in the triangle inequality. These columns span the full space. But the overlap of $y\otimes\bar y$ with j Bell pairs is $2^{-j/2}\|y\|^2\ge2^{-j/2}a(x)^2>1$. This contradiction proves the criterion. We do not determine the largest m for which it holds.

## 4. Interpolation with a uniform finite-size bound

Let a be any norm on a finite-dimensional complex Hilbert space with
$\|x\|\le a(x)\le B\|x\|$ and let $D=a^*$. For $0<\theta<1$ write

$$
 I_\theta=[\|\cdot\|,a]_\theta,\qquad
 J_\theta=I_\theta^*=[\|\cdot\|,D]_\theta,\qquad
 M_\theta(y)=\sup_{x\ne0}
    \frac{|\langle y,x\rangle|}{\|x\|^{1-\theta}a(x)^\theta}.
$$

We identify Hilbert duals in the usual way. Analytic functions on the dual side have values in the complex linear dual. Endpoints are the given norms. We will use

$$
            M_\theta(y)\le J_\theta(y)
               \le C(2+\log B)M_\theta(y)
                     \qquad(0\le\theta\le1),                       \tag{11}
$$

with a numerical constant independent of dimension and $\theta$.

### 4.1. The interpolation model

The primal norm is the least possible maximum boundary norm of a bounded analytic function f on $0<\Re z<1$ with $f(\theta)=x$. We use essential suprema of the Hilbert norm on the left and a on the right. The dual identification is the finite-dimensional case of Calderón duality, see [Kalton and Montgomery-Smith, Theorem 4.4](https://kaltonmemorial.missouri.edu/assets/docs/Interpolation-Handbook2003.pdf#page=9).

For clarity, the isometry in this boundary-value model follows directly. Map the strip to the disk with $\theta$ at the origin. Give the two arcs the corresponding endpoint norms. One may minimize the root mean square of boundary norms of analytic $H^2$ functions instead. In fact, if the boundary norm is $p(t)$, take a scalar outer function g of modulus $\max(p,\epsilon)$ and positive value at zero, obtained by exponentiating the analytic completion of the Poisson integral of $\log\max(p,\epsilon)$. Its inverse is bounded and $g(0)\le\|\max(p,\epsilon)\|_2$. Replacing f by $g(0)f/g$ keeps the center and bounds the boundary norm by $g(0)$. This function is bounded by the scalar Poisson formula applied to its coordinates. Let $\epsilon$ decrease to zero.

A dual functional on the center acts by evaluation on this analytic subspace of the boundary $L^2$ space. Extend it isometrically by Hahn–Banach. The dual density has the same root mean square bound in the pointwise dual norms. With the bilinear integral pairing, its negative Fourier coefficients vanish by testing positive monomials. Its constant coefficient is the prescribed functional. It is thus the boundary value of an analytic dual $H^2$ function. The opposite inequality follows by averaging the analytic pairing and using Cauchy–Schwarz. This proves the isometry, including the absence of a dimensional constant.

### 4.2. Fourier decomposition in the strip

Balancing the constant vector x by a scalar exponential gives $I_\theta(x)\le\|x\|^{1-\theta}a(x)^\theta$ and the first inequality of (11). For the converse, take an admissible f with both boundary norms at most one. Define

$$
 x_s=\frac1{2\pi}\int_{\mathbb R} e^{-t^2} f(\theta+it)e^{-ist}\,dt .
$$

Moving the integration line of $e^{(z-\theta)^2}f(z)e^{-s(z-\theta)}$ to each boundary gives

$$
          \|x_s\|\le C e^{\theta s},\qquad
          a(x_s)\le C e^{-(1-\theta)s}.                            \tag{12}
$$

The Gaussian controls the horizontal ends. One may first move to interior lines approaching each boundary and use boundedness and dominated convergence. The product $\|x_s\|^{1-\theta}a(x_s)^\theta$ is at most C on the full real line. For $s>0$ it is at most $C e^{-(1-\theta)s}$ by $\|\cdot\|\le a$. For $s<-\log B$ it is at most $C B^\theta e^{\theta s}$ by the opposite comparison. In particular Fourier inversion at zero is absolutely convergent. Pairing $f(\theta)=\int x_s\,ds$ with y gives

$$
 J_\theta(y)\le C\left(\log B+\theta^{-1}+(1-\theta)^{-1}\right)
                         M_\theta(y).
$$

To obtain (11) uniformly, put $\delta=(2+\log B)^{-1}$. Both $M_\theta$ and $J_\theta$ are nonincreasing in $\theta$. For the latter, given a dual witness function f at $\theta_1$, evaluate $f(z\theta_1/\theta_2)$ at $\theta_2\ge\theta_1>0$. Its new right boundary has D norm at most one by the three-lines theorem and $D\le\|\cdot\|$. At zero the constant dual function suffices. Also $M_\alpha\le B^{\beta-\alpha} M_\beta$ for $\alpha\le\beta$. On $[0,\delta]$ use $J_0=M_0$, and on $[1-\delta,1]$ use the interior estimate at $1-\delta$. In each case the extra factor is at most $B^\delta\le e$. This proves (11).

### 4.3. Tensor products and projections

For the stabilizer dictionary on N qubits, $B=2^{N/2}$ suffices by the computational basis expansion. Tensoring primal analytic functions pointwise gives
$I_\theta(x\otimes y)\le I_\theta(x)I_\theta(y)$ because the atomic norm is submultiplicative. Pairing with primal optimizers gives $J_\theta(u\otimes v)\ge J_\theta(u)J_\theta(v)$. If the first factor has at most four qubits, (4) gives the reverse inequality by tensoring dual analytic functions pointwise. The endpoint bound must hold for all boundary vectors of those functions. Multiplicativity on a single prescribed ray would not suffice.

For any nonzero projection P define
$J_\theta(P)=\max_{\|y\|=1,\ y\in{\rm im}P}J_\theta(y)$
and similarly for $M_\theta$. Hilbert duality gives
$M_\theta(P)=\sup_{\|x\|=1}\|Px\|/a(x)^\theta$.
Since the first factor is a line,

$$
 J_\theta(u_1\otimes\cdots\otimes u_l\otimes P)
                     =J_\theta(P)\prod_{i=1}^l J_\theta(u_i) .       \tag{13}
$$

The pure factors may differ, each on at most four qubits. The residual P is arbitrary and can depend on the total size. By (11), the penalty $-2\log M_\theta$ of the combined experiment differs from $-2\log$ of the right side of (13) by a quantity in $[0,O(\log(2+N))]$. This loss is charged once for the entire system. The image of two higher-rank projections can contain entangled vectors, so the pure-line step in (13) cannot simply be omitted.

## 5. The success exponent and its threshold

### 5.1. Penalty duality

The budgeted probabilities are supermultiplicative under concatenation, so the limit in $E_P$ exists and is an infimum of finite rates. It is finite by averaging over a computational basis. Concatenating blocks at two budgets in rational proportions gives rational convexity of the exponent. Monotonicity and local boundedness then give convexity and continuity in the interior. By the triangle inequality,

$$
                  S_n(P,R)\le e^{nR} S_n(P,0).
$$

Here the states with extent one are precisely the stabilizer lines by equality in the Hilbert triangle inequality. It follows that $E_P$ is continuous at zero and its slopes on the closed half-axis belong to $[-1,0]$. It vanishes for $R\ge b\log2$.

For $0\le\theta\le1$ put

$$
 h_P(\theta)=\lim_{n\to\infty}-\frac2n\log M_\theta(P^{\otimes n})
             =\inf_{R\ge0}\{E_P(R)+\theta R\}.                      \tag{14}
$$

The limit is an infimum by tensor products. At each n the penalized exponent is the infimum of the budgeted exponent plus $\theta R$ since one may choose the actual cost of the test vector. The two infima commute, proving (14). The slope bounds imply

$$
 E_P(R)=\max_{0\le\theta\le1}\{h_P(\theta)-\theta R\},
        \qquad c_P=\sup_{0<\theta\le1} h_P(\theta)/\theta .          \tag{15}
$$

In (13) take n pure copies of u and the residual projection $P^{\otimes n}$. Divide the log error of (11) by n and pass to the limit. This yields

$$
 h_{u\otimes P}(\theta)=h_u(\theta)+h_P(\theta),\qquad
                       h_u(\theta)=-2\log J_\theta(u).
$$

The function $R\mapsto\min_{0\le s\le R}(E_u(s)+E_P(R-s))$ is convex, continuous, nonincreasing, with slopes in $[-1,0]$. Its transform in (14) is the same sum. Equation (15) gives the first part of (1). Since both exponents are nonnegative and their zero sets are closed rays, their thresholds add. For a pure line on at most four qubits this also gives the single-block formula

$$
                 E_u(R)=\max_{0\le\theta\le1}
                          \{-2\log J_\theta(u)-\theta R\}.          \tag{16}
$$

### 5.2. Identification with a regularized pure-target cost

We give the full argument, including subexponentially small overlaps. For every fixed nonzero P let

$$
 r_P=\inf_{j\ge1}\frac1j
             \min_{\substack{y\in{\rm im} P^{\otimes j}\\ \|y\|=1}}
                    \mathcal R(y).
$$

Only the reference in $\mathcal R$ can be mixed. The candidate targets in the subspace are pure. The sequence of minima is subadditive. We prove $c_P=r_P$.

Two elementary facts are useful. Any expansion $x=\sum c_s s$ yields

$$
 |x\rangle\langle x|\ \preceq\
          \big(\sum |c_s|\big)^2 \omega,\qquad
          \omega=\sum_s\frac{|c_s|}{\sum |c_s|}|s\rangle\langle s|.
                                                                    \tag{17}
$$

This follows from weighted Cauchy–Schwarz. If $\omega=\sum p_s |s\rangle\langle s|$ is positive definite, expanding $x=\omega\omega^{-1}x$ gives
$\xi(x)\le\langle x,\omega^{-1}x\rangle$.
Conversely, take $\omega$ constructed in (17) from an expansion attaining $a(x)$. On the support of this particular reference, conjugating (17) by $\omega^{-1/2}$ gives $\langle x,\omega^{-1}x\rangle\le\xi(x)$. This choice need not minimize the relative entropy. In particular $\mathcal R(x)\le\log\xi(x)$ for a unit vector x by scalar Jensen in the spectral measure. This is the pure-state robustness representation, for which see also [Seddon et al.](https://arxiv.org/pdf/2002.06181#page=8).

Suppose $R>r_P$. Choose a fixed j, a unit vector y in the indicated image, and a positive definite stabilizer mixture $\omega$ with
$-\langle y,\log\omega\,y\rangle<jR$. Positive definiteness can be obtained with arbitrarily small loss by mixing in the maximally mixed state. For l copies of y, cut the spectrum of $-\log\omega^{\otimes l}$ above $jlR'$ with the mean rate strictly below $R'<R$. The spectral distribution is a sum of independent bounded random variables, so the discarded squared norm is exponentially small. The inverse-reference bound gives extent at most $e^{jlR'}$ before normalization. Normalization and fewer than j leftover copies, filled by any exact image vector, cost sublinear log overhead. This produces exponentially small failure probability for every sufficiently large n.

Conversely, suppose $E_P(R)=0$. Take optimal unit inputs with $\xi(x)\le e^{nR}$ and $\|P^{\otimes n}x\|=e^{-o(n)}$. Put $L=\sum_{i=1}^n(I-P_i)$ where $P_i$ tests the ith block. Its zero eigenspace is the desired image. Given $0<\alpha<1/2$, choose a constant $0<\beta<\alpha$ so small that
$2(\alpha-\beta)\sqrt{\beta}>h(\beta)$, with h binary entropy in nats. Set $m=\lfloor\beta n\rfloor$, $l=\lfloor\alpha n\rfloor-m$ and use the Chebyshev polynomial of the first kind to define

$$
 f(j)=\prod_{i=1}^m(1-j/i)
       \frac{T_l((n+m+1-2j)/(n-m-1))}
            {T_l((n+m+1)/(n-m-1))}.
$$

For large n, $f(0)=1$, the first m positive integers are roots, and for $m<j\le n$ the product has modulus $\binom{j-1}{m}\le e^{nh(\beta)+o(n)}$. The Chebyshev numerator is bounded by one and the denominator has logarithm at least $2l\sqrt{(m+1)/n}-\log 2$. This uses $\operatorname{arcosh}((1+x)/(1-x))=2\operatorname{atanh}\sqrt x$. Hence $|f(j)|\le e^{-c_\alpha n}$ on all positive integers through n, with $c_\alpha>0$ independent of n.

The Pauli expansion of $f(L)$ is supported on words touching at most $\alpha n$ blocks, since the degree is at most $\alpha n$. There are at most
$\exp(n[h(\alpha)+2b\alpha\log2]+o(n))$
such words. The sum of squared Pauli coefficients is at most one by normalized Hilbert–Schmidt orthogonality and the operator norm bound. Applying a Pauli preserves a, so Cauchy–Schwarz bounds the multiplication factor on $\xi$ by that word count. The norm before normalization is at least $e^{-o(n)}$. Thus the normalized filtered vector z has

$$
    \log\xi(z)\le n[R+h(\alpha)+2b\alpha\log2]+o(n),
$$

and it is exponentially close in norm to $y=P^{\otimes n}x/\|P^{\otimes n}x\|$. The normalization term is essential even though it vanishes as a rate.

Choose a minimizing expansion of z in (17), and replace its reference by $\sigma=(\omega+2^{-bn}I)/2$. Then $\|\log\sigma\|\le(bn+1)\log2$, and (17) and Jensen give
$-\langle z,\log\sigma\,z\rangle\le\log(2\xi(z))$.
Consequently

$$
 n r_P\le\mathcal R(y)\le\log(2\xi(z))
                       +2\|y-z\|(bn+1)\log2.
$$

Letting n tend to infinity and then $\alpha$ to zero gives $r_P\le R$. This proves $c_P=r_P$ and the claimed threshold properties. A pure line has $r_u=\mathcal R^\infty(u)$. This proves (1) and proves (2) when v is pure. Section 6 gives the assertion for any v. In view of (15) and (16), each small pure factor has the representation

$$
        \mathcal R^\infty(u)
            =\sup_{0<\theta\le1}\frac{-2\log J_\theta(u)}{\theta}.
$$

The regularization in this identity acts on the whole pure target and is performed before comparing it to any other target.

## 6. Mixed remainders and varying local targets

The argument with two projections proves (2) for pure v. To include mixed remainders we control a partial inner product, uniformly over the dimension of the unmeasured system. For a linear functional f on A let

$$
 \mathcal B(f)=\sup_{B,\ s\in\mathcal S_{AB}}
                    a_B\big((f\otimes I_B)s\big) ,
$$

where B ranges over finite qubit registers. This norm is finite. Expanding f in stabilizer bras bounds it by the corresponding atomic norm, since a stabilizer projection on part of a pure stabilizer leaves a subnormalized stabilizer or zero. In particular every bound for the contraction of a stabilizer column extends to arbitrary inputs with their atomic norm as a factor. Thus $\mathcal B$ is submultiplicative under tensor products of functionals. For up to four input qubits (10) and the product lower bound give $\mathcal B(f)=D(f)$, identifying the dual with vectors as in Section 4.

### 6.1. Exponentially accurate tests

Let $u$ be as in Theorem 1 and set $r=\mathcal R^\infty(u)$. For every $\epsilon>0$ and all sufficiently large l there exists a unit vector $y_l$ for which

$$
    \|y_l-u^{\otimes l}\|\le e^{-c l},\qquad
    \mathcal B(\langle y_l|)^2\le e^{-l(r-\epsilon)}
                                                                    \tag{18}
$$

with some $c>0$ depending on the target and the slack. If $r\le\epsilon$, use the exact product, since $\mathcal B(\langle u|)=D(u)\le1$.

Otherwise choose $0<\theta<1$ and a bounded analytic function g on the strip taking values in the dual of the **single-block** space. Require $g(\theta)=\langle u|$ and endpoint bounds at most J in the Hilbert and D norms, respectively, with
$-2\log J/\theta>r-\epsilon/2$. This follows from (15)–(16) and interpolation duality. Interior parameters suffice because $h_u$ is the infimum of affine functions of slopes in $[0,m\log2]$, hence continuous up to the endpoints.

Apply the Fourier integral in (12) to $g(z)^{\otimes l}$ in the dual space, including the single Gaussian factor used there. Write $f_s$ for the resulting functional. The horizontal-line comparisons give

$$
       \|f_s\|\le C J^l e^{\theta s},\qquad
       \mathcal B(f_s)\le C J^l e^{-(1-\theta)s}.
$$

The second estimate follows on the right boundary by submultiplicativity of $\mathcal B$ and its single-block equality with D. It controls all finite remainder dimensions simultaneously. The integral over the full line is $\langle u|^{\otimes l}$. Keep only $s\ge s_0=l(-\log J-\delta)/\theta$ for a fixed sufficiently small $\delta>0$. The discarded Hilbert norm is at most $C e^{-l\delta}/\theta$. The retained $\mathcal B$ norm is at most

$$
             \frac C{1-\theta}
              \exp\!\left(\frac l\theta[\log J+(1-\theta)\delta]\right).
$$

Choosing $\delta$ first and normalizing proves (18). No uniform limit in $\theta$ was taken.

### 6.2. A one-shot inequality with the side system retained

Let $\rho_{AB}$ be any state, y a unit vector on A,
$p=\langle y|\rho_A|y\rangle$ and $b=\mathcal B(\langle y|)^2$. Then

$$
 \mathcal R(\rho_{AB})\ \ge\
       \mathcal R(\rho_B)-p\log b-h(p).                              \tag{19}
$$

Here and below we use the usual data processing, joint convexity, and entropy inequalities, as in [Watrous, The Theory of Quantum Information, Chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=273).

To prove (19), take a stabilizer mixture $\omega_{AB}$ and measure $\{|y\rangle\langle y|,I-|y\rangle\langle y|\}$ on A, discarding A and keeping the flag. Denote the subnormalized reference outputs by $\omega_s,\omega_f$. By (17) applied to every contracted pure column, $\omega_s\preceq b\,\sigma_s$ for some $\sigma_s\in\mathcal M_B$. Also $\omega_f\preceq\operatorname{Tr}_A\omega_{AB}\in\mathcal M_B$ since the reduction of a pure stabilizer is a normalized stabilizer code projector. The measurement is used only in the data processing inequality and need not be a stabilizer operation.

Write $\rho_s,\rho_f$ for the conditional normalized outputs of the tested state. Operator monotonicity of the logarithm bounds the success contribution to the flagged relative entropy below by
$p[\mathcal R(\rho_s)+\log p-\log b]$. The failure contribution is at least
$(1-p)[\mathcal R(\rho_f)+\log(1-p)]$. Singular cases follow by positive regularization, and zero probabilities contribute zero. Joint convexity makes $\mathcal R$ convex, and $p\rho_s+(1-p)\rho_f=\rho_B$. Taking the infimum over the original references proves (19).

For $\rho_{AB}=u^{\otimes l}\otimes v^{\otimes l}$ with an arbitrary fixed density operator v, apply (18) and (19), divide by l and let $\epsilon$ decrease to zero. This supplies the missing lower bound in (2). The upper bound follows by taking product references. In fact the argument gives the stronger dimension-uniform estimate

$$
   \mathcal R(u^{\otimes l}\otimes\sigma_B)-\mathcal R(\sigma_B)
                         =l\,\mathcal R^\infty(u)+o(l)               \tag{20}
$$

for arbitrary $\sigma_B$ depending on l. The upper bound here uses the one-copy cost of the whole block $u^{\otimes l}$.

### 6.3. A uniform local version

**Theorem 3.** Let $A_1,\ldots,A_N$ be disjoint registers of one to four qubits each, with arbitrary pure lines $u_i$ and an arbitrary finite remainder B. Write $\rho$ for a joint density operator and $\delta_i=1-\langle u_i|\rho_{A_i}|u_i\rangle$. For every $\epsilon>0$ there is a finite $C_\epsilon$ independent of B, of N and of the list of lines such that

$$
 \left|\mathcal R(\rho)-\mathcal R(\rho_B)
              -\sum_{i=1}^N\mathcal R^\infty(u_i)\right|
 \le \epsilon N+C_\epsilon\left(1+\sum_i\delta_i\right).             \tag{21}
$$

The same bound holds with both occurrences of $\mathcal R$ on the left replaced by $\mathcal R^\infty$. In particular vanishing mean local infidelity is sufficient for an $o(N)$ error. The state need not be close in global trace distance to a product.

**Proof.** On each of the four compact spaces of lines the function $r(u)=\mathcal R^\infty(u)$ is continuous. It is upper semicontinuous as an infimum of continuous costs from fixed powers and fixed positive definite references. It is lower semicontinuous by the supremum in (15)–(16). Let $\eta>0$ be a small auxiliary tolerance.

Fix a line u. Choose l so large that (18) applies with slack $\eta$, the test has success at least $1-\eta/2$ on $u^{\otimes l}$, $\log 2\le\eta l$, and $\mathcal R(u^{\otimes l})\le l(r(u)+\eta)$. For an l-block register G with marginal sufficiently close to $u^{\otimes l}$ in trace norm, the test still has success at least $1-\eta$, its marginal entropy obeys $S(\rho_G)\le\eta l$, and $\mathcal R(\rho_G)\le l(r(u)+2\eta)$. For the last assertion take a fixed positive definite near-optimal reference, absorbing strict slack by narrowing the neighborhood. All these choices concern a fixed finite block. For any joint state with residual system C, (19) now implies

$$
  \mathcal R(\rho_{GC})-\mathcal R(\rho_C)
               \ge l r(u)-O(\eta l),
$$

using $r(u)\le4\log2$. The reverse estimate follows by using a product reference and the mutual information bound

$$
 \mathcal R(\rho_{GC})\le\mathcal R(\rho_C)+\mathcal R(\rho_G)
                                      +I(G:C)_\rho,\qquad
                     I(G:C)_\rho\le 2 S(\rho_G).
$$

The constants in $O(\eta l)$ are absolute.

Choose a neighborhood of u and a positive local error cutoff so that any l targets in the neighborhood with individual errors below the cutoff meet these marginal conditions, and $|r(u_i)-r(u)|\le\eta$. This is possible because the failure of the product line test on G is bounded by the sum of the local failures against u, and fidelity to a pure vector controls trace distance. No independence assumption is needed.

Take a finite subcover of the four spaces and the minimum of the resulting positive cutoffs. Set aside indices violating this common cutoff. Their number is bounded by a constant times $\sum_i\delta_i$. Assign each remaining target to one covering neighborhood and form groups of its associated size l, leaving only a bounded number of unused indices. Trace out complete groups one at a time and telescope the two estimates. Their marginal hypotheses are unchanged. For a leftover register of m qubits the increment lies between zero and $2m\log2$, by partial trace and by using the maximally mixed reference on that register with the conditional entropy bound. The targets on those registers have cost at most $m\log2$. Choosing $\eta$ small enough gives (21). Finally apply (21) to arbitrarily many copies of the entire state with the repeated list, and divide by the number of copies. The same constants work, proving the regularized assertion. $\square$

## 7. Maximum magic and a separation from tensor powers of a body diagonal

We use the single-qubit convention of [Deckers, Neumann, Kampermann and Bruß, equation (27) and the sentence following it](https://arxiv.org/pdf/2605.22392v1#page=6). Here T is a body-diagonal pure state with Bloch vector $(1,1,1)/\sqrt3$ up to Clifford equivalence. This convention matters because an equatorial state is also called T in circuit synthesis.

**Corollary 4.** On two and three qubits, the maximum values of both the one-copy and regularized relative entropies of magic, including mixed inputs, are respectively

$$
                  \log\frac{6}{2+\sqrt3},\qquad \log\frac{12}{5}.
$$

In either dimension the maximizers are exactly the pure Clifford orbit from Theorem 2. For every $n\ge3$, the state $T^{\otimes n}$ fails to maximize the one-copy relative entropy and also fails to maximize its regularization. A single replacement of three factors gives a strict improvement for all these n.

**Proof.** For every unit vector x on m qubits,

$$
 -\log F(x)\le\mathcal R(x)\le\log\xi(x)\le-\log f_m .
$$

The first inequality is Jensen's inequality in the reference spectral measure, the second was proved in Section 5.2, and the last follows by norm duality. Equality in the last bound requires a norming witness of Euclidean norm $1/\sqrt{f_m}$ parallel to x. Thus the maximizers of $\log\xi$ and $\mathcal R$ among pure states are exactly the minimizers of $F$. This extremal coincidence is a case of the general [golden-state principle of Regula, Bu, Takagi and Liu](https://arxiv.org/pdf/1909.11677#page=6). In dimensions covered by Theorem 2, $F$ multiplies on powers of these minimizers. The Jensen bound therefore also gives $\mathcal R^\infty(x)=-\log f_m$ on them.

For a mixed input $\rho$ use the usual minimum of Umegaki relative entropy to $\mathcal M_m$, and the infimum of its per-copy values on powers. By joint convexity the first quantity is convex, and the second is bounded above by it. In the indicated two dimensions there are only finitely many pure maximizing lines. Every support of rank at least two contains a nonmaximizing line, which can be subtracted with a sufficiently small positive weight while preserving positivity. This gives a decomposition with a strict loss by convexity, ruling out mixed maximizers.

Write $w=(-1+2i,1,1,1,1,1,1,1)/\sqrt{12}$ and $p=(1+1/\sqrt3)/2$. By multiplicativity of F and the product upper bound on $\xi$, both entropies coincide on the two products below and their difference is

$$
 \mathcal R(w\otimes T^{\otimes(n-3)})-\mathcal R(T^{\otimes n})
                     =\log\frac{p^3}{5/12}>0 .
$$

Indeed $p^3=1/4+5/(12\sqrt3)>5/12$. This proves the corollary.

The literal tensor-power maximization proposal after equation (27) of the cited version therefore holds at two qubits and fails for every $n\ge3$. The two-qubit conclusion also follows from the result of Shen, Yin and Zhang cited above and the extremal coincidence principle. The separate question about commutation with closest references is unaffected. Even the negative part alone needs little machinery. The displayed vector has all nontrivial Pauli expectations of modulus $1/3$, which bounds its fidelity by $5/12$, and the body-diagonal state has an optimal stabilizer mixture with itself as an eigenvector. The exact minimization in Section 2 additionally gives the global three-qubit optimum and all equality cases.

## 8. Checks and limitations

For a stabilizer line the exponent is zero at every nonnegative rate. At the opposite extreme, suppose a pure line satisfies $\xi(u)=1/F(u)$ and the two quantities multiply on its powers. The single-column bound yields $E_u(R)\ge(-\log F(u)-R)_+$. Using exact copies on a suitable fraction of the blocks and nearest stabilizers on the rest gives equality. This checks the sign of the penalty in (14) and the cost split in (1).

There is no restriction on the size or purity of the remainder v in (2). The distinguished factor must be pure and satisfy the dimension hypothesis, or admit the same endpoint contraction proof. We leave open the comparison for arbitrary mixed pairs. Neither one-copy entropy additivity nor additivity for the minimum number of stabilizer columns follows from the argument. Determining the first dimension at which the criterion in Section 3.2 fails remains a separate extremal problem.

## Research disclosure

This manuscript was developed with OpenAI Codex for mathematical derivation, exposition and computational checks. It has not undergone independent human peer review or formal verification. No priority claim is made.
