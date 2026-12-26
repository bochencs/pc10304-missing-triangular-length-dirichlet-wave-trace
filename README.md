# Absence of a Positive Periodic-Ray Length from the Dirichlet Wave Trace (PC-10304)

This repository provides a complete, self-contained resolution (**Answer: Yes — Explicit Smooth Strictly Convex Construction**) of **PC-10304** (*Absence of a positive periodic-ray length from the Dirichlet wave trace*, resolving the all-orders single-table smooth problem left open by Koval and Vig, `arXiv:2408.09238v2`, Theorem 1.1 and §2.3).

## Main Result

**Theorem.** There exists a bounded planar domain $\Omega \subset \mathbb{R}^2$ with $C^\infty$ boundary of strictly positive curvature for which $L = 3\sqrt{3}$ is an isolated positive billiard length (strictly below the perimeter $|\partial\Omega|$), realized by exactly four primitive nondegenerate equilateral-triangle closed reflected rays $T_0, T_1, T_2, T_3$, such that the Dirichlet wave trace
$$w(t) = \sum_{k} \cos(t\lambda_k)$$
is represented by a $C^\infty$ function on an open interval $I \ni L$. In particular, the Poisson inclusion $\operatorname{sing\,supp}(w) \subseteq \{0\} \cup \pm \overline{\mathcal{L}}$ is strict at a genuine positive periodic-ray length of a single smooth strictly convex planar billiard.

### Key Construction

1. **Four equilateral triangles with distinct Maslov phases (Section 1):** Placing four irrationally rotated triples of boundary marks on the unit circle with $R = 1$, $R' = 0$, and prescribed positive curvatures yields identical $|\det H_r| = b^3/4$ ($b = \sqrt{3}/4$), nonvanishing diagonal inverse entries $(H_r^{-1})_{33} \in \{-12, 12, -5, 5\}/b$, and signatures $\operatorname{sgn} H_r = -3, -1, +1, +3$, so the four leading phases $e^{i\pi(2r-3)/4}$ sum to $0$ identically for every allowed graph.
2. **Length isolation and $C^3$-stability (Section 2):** A generic perturbation $R_* = R + u v$ flat at the marks eliminates all other length-$L$ rays by Sard's theorem; strict convexity and logarithmic incidence bounds yield a $C^3$ ball around $R_*$ and open interval $I \ni L$ on which only $T_0, T_1, T_2, T_3$ occur.
3. **Local boundary-layer trace formula and all-orders inductive cancellation (Sections 3–5):** Using the retarded free single-layer identity $V\Lambda = 1$ (no global resolvent inversion needed), Hadamard's variational formula $\dot{w}(t) = \frac{t}{2} B_f(t)$, and a Baire-category argument on integer frequencies, prescribing $(2j+2)$-th radial derivatives at the third vertices of $T_0, T_1$ (whose phases differ by $i$) leaves coefficients $W_0, \dots, W_{j-1}$ invariant while shifting $W_j$ surjectively over $\mathbb{C}$. Summing sharply localized bumps $h_j$ with $\|h_j\|_{C^{j+2}} < \delta_0 2^{-j}$ yields a single $C^\infty$ strictly convex table $R_\infty = R_* + \sum_{j\ge 1} h_j$ with $W_j = 0$ for all $j \ge 0$, hence $\rho w \in C^\infty$.

## Quick Reproduction

Requires Python 3.9+ (pure standard library):

```bash
python3 -I -B check_10304.py
```

Expected output matches [`check_output.txt`](check_output.txt), verifying all four triangle Hessians, determinants, eigenvalue counts, inverse entries, all 24 marked orderings, and exact leading phase cancellation.

## Repository Contents

- [`PROOF.md`](PROOF.md) — Complete five-section proof.
- [`paper.pdf`](paper.pdf) / [`paper/main.pdf`](paper/main.pdf) / [`paper.tex`](paper.tex) — Typeset LaTeX manuscript and source.
- [`check_10304.py`](check_10304.py) & [`check_output.txt`](check_output.txt) — Exact rational verification script and captured output.
- [`AI_TRAJECTORY.md`](AI_TRAJECTORY.md) & [`trace/session_trace.jsonl`](trace/session_trace.jsonl) — Sanitized chronological AI trajectory (`137` events across `2` sessions).
- [`CITATION.cff`](CITATION.cff) & [`SHA256SUMS`](SHA256SUMS) — Citation metadata and SHA-256 manifest.
