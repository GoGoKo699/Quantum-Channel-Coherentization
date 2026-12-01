# Quantum Channel Coherentization

**How many uses of an unknown physical channel are needed before a spectral quantum algorithm can use its matrix coherently?**

For unknown unital channels, this repository establishes the optimal dimension order at fixed accuracy and the optimal precision order at fixed dimension. The dimension obstruction comes from extracting an unknown unitary's inverse. A family of noisy channels gives the separate precision obstruction by turning an unknown dephasing rate into a coherent phase.

## Principal result

Let $`\mathcal E`$ be a memoryless unital channel on $`\mathbb C^d`$, let $`L_{\mathcal E}`$ be its Liouville matrix in the [stated vectorization convention](science/model.md), and define

```math
\mathsf H(L_{\mathcal E})
=\begin{pmatrix}0&L_{\mathcal E}\\L_{\mathcal E}^\dagger&0\end{pmatrix}.
```

The input interface is ordinary forward channel access. The output guarantees are in the **unhalved diamond norm**, including arbitrary reference-entangled data.

| Requested quantum output | Constructive ordinary-channel cost | Necessary cost |
| --- | --- | --- |
| Evolution $`e^{-it\mathsf H(L_{\mathcal E})}`$ | $`2m`$ calls with error at most $`(4d^2+2)t^2/m`$ | At $`t=\pi/2`$ and error $`\epsilon`$: $`q\ge d^2(1-\epsilon/2)-1`$ |
| Complete unitary with exact designated block $`\mathsf H(L_{\mathcal E})/\pi`$ | $`O(d^2\delta^{-1}[1+\log(1/\delta)]^2)`$ calls for full-channel error $`\delta`$ | $`q\ge d^2(\pi^{-2}-\delta/2)-1`$ |

At any fixed sufficiently small accuracy, the necessary and sufficient call order is therefore

```math
\boxed{Q(d)=\Theta(d^2).}
```

For $`n`$ input qubits this is $`\Theta(4^n)`$. At fixed $`d\ge2`$, the [precision bounds](science/precision-cost.md) give $`\Theta_d(\max\{1,t^2/\epsilon\})`$ calls for evolution when $`0\lt\epsilon\le1/8`$ and $`|t|\ge8\pi\epsilon`$, and $`\Theta_d(1/\delta)`$ calls for a complete block unitary at small error. A second block construction removes precision logarithms at fixed dimension by averaging over a Choi calibration. The best joint dimension and precision dependence remains open.

The construction generates coherent controls and inverses of its output operations with the same query order. It does not require controlled or inverse access to the unknown channel, a Stinespring dilation, a Kraus description or QRAM. The [resource account](science/resources.md) charges every Choi-program preparation and separates queries from known gates, finite synthesis and workspace.

## Mechanism and consequence

A fresh Choi state and a known controlled swap form one mixed program. Its partially transposed first moment contains the desired Liouville matrix. For unital channels, the relevant program marginal is maximally mixed, so the collision second moment is exactly the identity. The inherited program-variance estimate then gives the quadratic construction.

For a unitary channel, $`L_U=U\otimes\overline U`$. The Hermitian lift also contains $`U^\dagger\otimes U^{\mathsf T}`$. A single forward use of a designated block can consequently herald the inverse of $`U`$ with constant probability. The known robust inversion fidelity bound forces the quadratic dimension cost even when the compiler's inverse is unavailable.

The Liouville construction, Hermitian-preserving map exponentiation, variance estimate, polynomial transformation and inversion theorem are credited in [related work](references/RELATED_WORK.md). The unital-case compiler is matched in dimension by inverse extraction and in time and precision by the unital dephasing family. The original Liouville preprint already advertised the improved exponent before its generic error bound was corrected; that version history is stated explicitly rather than treated as a new numerical scaling alone.

With the additional promise of a known depolarizing probability below one, the same compiler and a known commuting correction also approximate a clean unknown unitary from its noisy channel. The [worked channel examples](science/examples.md) derive that finite-noise upper bound and its calibration and precision limits.

## Read the scientific account

| Question | Authoritative page |
| --- | --- |
| What is supplied, counted and produced? | [Model and normalization](science/model.md) |
| Why does the program marginal improve the full-channel bound? | [Collision compiler and proof](science/collision-compiler.md) |
| How is an exact designated block obtained with complete-unitary error control? | [Block-encoding compiler](science/block-encoding.md) |
| Why must every ordinary-query compiler pay the dimension cost? | [Inversion reduction and lower bound](science/dimension-lower-bound.md) |
| How much does precision cost at fixed dimension? | [Dephasing converse and averaged block calibration](science/precision-cost.md) |
| What do known gates, precision, memory and work return cost? | [Resources](science/resources.md) |
| What happens for unitary and noisy-unitary channels? | [Examples](science/examples.md) |
| What is matched and what remains open? | [Interpretation](science/interpretation.md) |
| Which results and methods are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Which finite identities and channels were checked? | [Verification](verification/README.md) |

The [science guide](science/README.md) connects the proof dependencies, and [llms.txt](llms.txt) maps reader intentions to the same authoritative files.

## Learn the project

The [learning guide](learning/README.md) starts from a physical channel and follows the two converse mechanisms to the resource frontier. Its single educational anchor is John Watrous, *The Theory of Quantum Information* (2018). The [source bridge](learning/WATROUS_BRIDGE.md) translates the book’s conventions and identifies the research ingredients supplied here. The [30-milestone map](learning/MILESTONES.md) connects background objects to the complete contribution; it is a common understanding map rather than a record of a reader’s progress.

## Reproduce the finite checks

```bash
python3 -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python3 verification/verify.py
OPENBLAS_NUM_THREADS=1 python3 verification/verify_precision.py
```

The checked-in [report](verification/report.json) records complex unital fixtures, nonunital boundaries, complete collision diagnostics, controlled extensions, inverse extraction and the known-noise correction. The precision checks test phase amplification, arbitrary block completions, Choi calibration and program sensitivity. Choi-distance diagnostics are finite consistency checks. The general results follow from the analytical proofs.

## Scope

The channel is promised unital and memoryless; that promise is not learned for free. The lower bound permits arbitrary known controls, memory and causal adaptation under a hard query cap. The output is an actual approximate quantum operation on vectorized data, rather than a classical estimate or a virtual expectation-value reconstruction. Physical implementation uses $`O(\log d)`$ program and work qubits even though the ideal output block needs only a constant number of extra flags.

The simultaneous dependence on dimension, time and precision remains open. The query bounds leave synthesis constants, hardware noise thresholds and application-level classical costs to separate analyses. Structured channel families and stronger supplied access can have lower costs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
