# Precision costs for coherent channel access

An ordinary use of an unknown unital channel can supply statistical information about its noise rate. The coherent Liouville evolution turns that rate into a phase. This difference fixes the cost of high precision, including when the input dimension is held fixed.

## Results and access

Use the [same memoryless forward access and unhalved diamond norm](model.md) as the main compiler. The query cap is a worst-case cap and permits known gates, coherent memory and adaptation. Every simulated use in an argument brings its own query budget. For each $`d\ge2`$ let the worst case range over the unital channels on $`\mathbb C^d`$.

| Target | Fixed-dimension query complexity | Regime |
| --- | --- | --- |
| Liouville evolution at time $`t`$ | $`\Theta_d(\max\{1,t^2/\epsilon\})`$ | $`0\lt\epsilon\le1/8`$, $`\lvert t\rvert\ge8\pi\epsilon`$ |
| Complete unitary channel with exact designated block $`\mathsf H(L_{\mathcal E})/\pi`$ | $`\Theta_d(1/\delta)`$ | Sufficiently small $`\delta`$ |

The existing [collision compiler](collision-compiler.md#finite-budget-theorem) supplies the evolution upper bound. The [averaged calibration construction below](#fixed-dimension-block-construction) closes the remaining logarithms in block accuracy at fixed dimension. The [collision-based block construction](block-encoding.md) retains the better dimension bound. For $`|t|\le\epsilon/2`$, the zero-query identity meets the evolution error by $`\Vert\mathsf H(L_{\mathcal E})\Vert=1`$. The constant-factor band between these time regimes is open here.

## A unital hard family

Choose a known Hermitian unitary $`Z`$ with $`Z|0\rangle=|0\rangle`$ and $`Z|1\rangle=-|1\rangle`$ and let

```math
\mathcal E_p=(1-p)\,\mathrm{id}+p\,\mathrm{Ad}_Z,\qquad
p\in[1/2,3/4].
```

The family is unital in every dimension. On the known vectorized operator $`|B\rangle\!\rangle`$ with $`B=|0\rangle\langle1|`$, its self-adjoint Liouville matrix has eigenvalue $`1-2p`$. The lift leaves the flag tensored with this vector invariant and acts there as $`(1-2p)X`$, where $`X`$ is the flag Pauli operator.

A fixed simulator for each ordinary call draws an independent Bernoulli bit with probability $`p`$ and applies the identity or $`Z`$ to the query wire according to the bit. The simulator also works when the wire is entangled with memory. For any strategy with at most $`n`$ queries, presampling $`n`$ bits and ignoring unused bits expresses its final state as a fixed channel of the classical product distribution. Thus its unhalved trace distance between $`p_0=1/2`$ and $`p_1=1/2+h`$ is bounded by twice the corresponding classical total variation. The relative entropy from $`p_0`$ to $`p_1`$ is

```math
D\bigl(\mathrm{Bern}(p_0)\,\Vert\,\mathrm{Bern}(p_1)\bigr)
=-\tfrac12\log(1-4h^2)\le\tfrac83 h^2
\qquad (0\lt h\le1/4).
```

The inequality follows from $`-\log(1-x)\le x/(1-x)`$. Additivity and Pinsker's inequality give an unhalved output distance at most $`(4/\sqrt3)\sqrt n\,h`$. Hence a constant output gap requires $`n=\Omega(h^{-2})`$, with no restriction on adaptivity.

## Evolution lower bound

Let $`k=\lfloor1/(4\epsilon)\rfloor`$, so $`k\epsilon\le1/4`$ and $`k\ge1/(8\epsilon)`$. Set $`h=\pi/(4k|t|)`$. The stated time regime makes $`h\le1/4`$. Start the flag in $`|0\rangle`$ and the Liouville register in $`|B\rangle\!\rangle`$. After $`k`$ ideal evolutions the flags for the two hypotheses are orthogonal. The first is unchanged and the second has accumulated a rotation of magnitude $`2h k|t|=\pi/2`$ about $`X`$.

The diamond-norm hybrid bound puts each actual output within $`k\epsilon`$ in trace norm of its ideal output. The actual hypotheses are separated by at least $`2-2k\epsilon\ge3/2`$. If each compiler invocation costs at most $`q`$ calls, the Bernoulli argument applies with $`n=kq`$. Consequently

```math
q=\Omega\!\left(\frac{1}{kh^2}\right)
=\Omega(kt^2)
=\Omega(t^2/\epsilon).
```

This positive lower bound also forces the integer query budget to be at least one. The collision upper bound is $`2\lceil(4d^2+2)t^2/\epsilon\rceil`$. Together the bounds give the stated fixed-dimension evolution cost.

## Complete block lower bound

For each hypothesis, let $`V_i`$ be any exact unitary whose designated block is $`\mathsf H(L_{\mathcal E_{p_i}})/\pi`$ and whose channel is within $`\delta`$ of the compiler's output. The guarantee allows the remaining blocks to depend on the channel. On the flag and $`|B\rangle\!\rangle`$ sector, the designated block is zero at $`p_0`$ and has norm $`2h/\pi`$ at $`p_1`$. Compression to that sector gives, for every real $`\phi`$,

```math
\Vert V_0-e^{i\phi}V_1\Vert\ge2h/\pi.
```

Let $`W=V_0^\dagger V_1`$. Choose the phase of any eigenvalue of $`W`$ to bring it to one. The bound then implies that two eigenvalues have chord separation at least $`2h/\pi`$. Their shorter angular separation $`\theta`$ lies in $`[2h/\pi,\pi]`$. On a balanced superposition of the two eigenvectors, alternate the unknown forward unitary with the fixed known $`V_0^\dagger`$. Under hypothesis zero the step is the identity. Under hypothesis one it is $`W`$. For $`k=\lceil\pi/(2\theta)\rceil`$ the relative phase $`k\theta`$ lies in $`[\pi/2,\pi]`$ and the ideal output trace-norm gap is at least $`\sqrt2`$. The number of steps satisfies $`k\le \pi^2/(4h)+1`$.

This is a binary discrimination reduction. The hypothetical pair of exact completions determines the fixed input and the known interleaving gate. The same gates are used under both hypotheses and the compiler is invoked only in its forward direction.

Take $`h=8\pi^2\delta`$ and $`0\lt\delta\le1/(32\pi^2)`$. Then $`h\le1/4`$ and $`k\delta\le1/32+\delta`$. The two compiled outputs remain a constant distance apart by the diamond hybrid bound. The Bernoulli argument with $`n=kq`$ gives $`q\ge c/(kh^2)=\Omega(1/\delta)`$ for a universal $`c>0`$.

## Fixed-dimension block construction

Prepare $`N`$ normalized Choi specimens of $`\mathcal E`$ using one ordinary query each. Write $`D=d^2`$ for their dimension. On each specimen choose a known Haar-random orthonormal basis and measure it. If the outcome vector is $`|v\rangle`$, record the Hermitian estimate

```math
S_v=(D+1)|v\rangle\langle v|-I_D.
```

The outcome density relative to uniform unit vectors is $`D\langle v|J_{\mathcal E}|v\rangle`$. The second moment of uniform rank-one projectors is $`(I+F)/(D(D+1))`$ on two copies, by unitary invariance and support on the symmetric subspace. Taking a partial trace against $`J_{\mathcal E}`$ gives $`\mathbb E S_v=J_{\mathcal E}`$. A finite weighted ensemble of known orthonormal bases with the same second moment also suffices. Such an ensemble exists because the Haar moment lies in the convex hull of basis-averaged moments, a compact set in finite dimension. For the average $`\widehat J`$ of the independent estimates,

```math
\mathbb E\Vert\widehat J-J_{\mathcal E}\Vert_F^2
\le\frac{D^2+D-1}{N}.
```

Reshuffle $`d\widehat J`$ into $`\widehat L`$ with the [same index convention](model.md#fixed-basis-and-vectorization) and set $`\widehat A=\mathsf H(\widehat L)/\pi`$, $`A=\mathsf H(L_{\mathcal E})/\pi`$. Reshuffling preserves Frobenius norm and the lift preserves operator norm. In particular $`\Delta=\widehat A-A`$ has zero mean and $`\mathbb E\Vert\Delta\Vert^2=O(d^6/N)`$.

For any Hermitian $`M`$ with $`\Vert M\Vert\le1/2`$ implement the known unitary

```math
V(M)=
\begin{pmatrix}
M & \sqrt{I-M^2}\\
\sqrt{I-M^2} & -M
\end{pmatrix}.
```

It is Hermitian, squares to identity and has exact designated block $`M`$. Use $`M=\widehat A`$ if $`\Vert\widehat A\Vert\le1/2`$ and use $`M=0`$ otherwise. The classical calibration record is discarded. The analysis compares the resulting averaged physical channel to $`\mathrm{Ad}_{V(A)}`$; a per-record guarantee is a different task.

To bound the averaging error, let $`r=1/2-1/\pi>0`$. On $`\Vert\Delta\Vert\le r`$ the whole segment $`A+s\Delta`$, $`0\le s\le1`$, has norm at most $`1/2`$. The power series of $`\sqrt{I-M^2}`$ on this ball has uniformly bounded first and second derivatives in operator norm. Indeed the first derivative of $`M^j`$ in direction $`\Delta`$ is a sum of $`j`$ ordered products, and its second derivative is a sum of $`j(j-1)`$ such products, each with two factors $`\Delta`$. The geometric weights $`(1/2)^{j-2}`$ make the second-derivative bound summable. Applying the product rule to $`V(M)YV(M)^\dagger`$ and using $`\Vert B(\cdot)C\Vert_\diamond\le\Vert B\Vert\Vert C\Vert`$ gives

```math
\mathrm{Ad}_{V(A+\Delta)}
=\mathrm{Ad}_{V(A)}+\mathcal D_A[\Delta]+\mathcal R_A(\Delta),\qquad
\Vert\mathcal R_A(\Delta)\Vert_\diamond\le C\Vert\Delta\Vert^2,
```

with a bounded linear derivative $`\mathcal D_A`$ and universal constants. In expectation the full linear term vanishes. Its contribution removed on the bad event costs at most a constant times $`\mathbb E[\Vert\Delta\Vert\mathbf1_{\{\Vert\Delta\Vert>r\}}]\le r^{-1}\mathbb E\Vert\Delta\Vert^2`$. The bad-event channels differ by at most two in diamond norm and the event has probability at most $`r^{-2}\mathbb E\Vert\Delta\Vert^2`$. Averaging all contributions gives full-channel error $`O(d^6/N)`$. Thus $`O(d^6/\delta)`$ ordinary queries suffice with ideal known gates, and fixed-dimension accuracy is exactly order $`1/\delta`$ when combined with the lower bound. The larger known basis measurements, classical estimates and unitary synthesis are additional implementation costs.

## Why the hard-family program cannot amplify dimension

The statistical argument can also expose a limit of a common lower-bound method. Suppose two channels can each be simulated as $`\mathcal E_\tau(X)=\mathcal N(X\otimes\tau)`$ by one fixed CPTP map $`\mathcal N`$ and program states $`\rho,\sigma`$. If **both** simulated channels are unital, then

```math
\Vert L_{\mathcal E_\rho}-L_{\mathcal E_\sigma}\Vert
\le 2\sqrt{2-2\sqrt{F(\rho,\sigma)}} ,
\qquad
F(\rho,\sigma)=\Vert\sqrt{\rho}\sqrt{\sigma}\Vert_1^2.
```

To see this, choose Uhlmann purifications $`|r\rangle,|s\rangle`$ with real overlap $`\sqrt F`$. Absorb the trace of the purification reference into $`\mathcal N`$ and write $`J_w=I\otimes|w\rangle`$. Then

```math
J_r X J_r^\dagger-J_s X J_s^\dagger
=J_r X J_{r-s}^\dagger+J_{r-s} X J_s^\dagger .
```

For test matrices $`X,Y`$ with unit Hilbert–Schmidt norm, let $`M=\mathcal N^\dagger(Y)`$. The trace pairing with the first term has absolute value at most $`\Vert M^\dagger J_r\Vert_F\Vert X J_{r-s}^\dagger\Vert_F`$. Kadison–Schwarz for the unital adjoint gives

```math
\Vert M^\dagger J_r\Vert_F^2
\le\mathrm{Tr}\!\left[J_r^\dagger\mathcal N^\dagger(YY^\dagger)J_r\right]
=\mathrm{Tr}\!\left[YY^\dagger\mathcal E_\rho(I)\right]=1.
```

For the second term, pair $`M J_s`$ with $`J_{r-s}X`$ and use $`M^\dagger M\preceq\mathcal N^\dagger(Y^\dagger Y)`$ and unitality of $`\mathcal E_\sigma`$. Each term is at most $`\Vert|r\rangle-|s\rangle\Vert`$. Taking the supremum over $`X,Y`$ gives the inequality.

This gives a dimension-independent bound on the coherent signal at fixed program fidelity. In particular, the difference of the ideal time-$`t`$ evolution channels has diamond norm at most $`2|t|\Vert L_{\mathcal E_\rho}-L_{\mathcal E_\sigma}\Vert`$ by the integral identity for the difference of two exponentials. Tensoring the programs to bound discrimination and amplifying this signal therefore cannot obtain a factor of dimension from an enlarged Liouville perturbation at fixed program fidelity. The earlier [nonunital reset witness](../references/RELATED_WORK.md#the-closest-channel-spectral-construction) can have that enlargement precisely because it lacks the unital normalization above. The simultaneous dimension–precision cost over unital channels remains open.
