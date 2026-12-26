# AI Derivation Trajectory Summary (PC-10304)

The full sanitized chronological trajectory is recorded in [`trace/session_trace.jsonl`](trace/session_trace.jsonl) (`137` events across `2` sessions spanning `2026-12-26T02:51:08.829Z` to `2026-12-26T03:30:30.218Z`).

## High-Level Summary

1. **Construction and microlocal cancellation proof (`session-1`):** Verified the open problem in Koval–Vig (`arXiv:2408.09238v2`, Theorem 1.1 and §2.3) and contrasted it with Hezari–Zelditch (`arXiv:1907.03882v2`), constructed the four irrationally rotated equilateral-triangle curvature jets giving equal $|\det H_r|$ and canceling Maslov phases, proved $C^3$-stable length isolation, derived the causal single-layer local trace formula $QV_1QV_1QV_1Q$, and proved all-orders inductive cancellation on a single $C^\infty$ table via Hadamard shape variations and a Baire-category argument, accompanied by exact rational checks (`check_10304.py`).
2. **Independent mathematical review (`session-2`):** Independently recomputed all four triangle Hessians, leading principal minors, linearized return-map traces and $\det(I - P)$, checked Melrose–Taylor propagation and Hassell–Zelditch single-layer symbols, verified the stationary-phase derivative count at relative order $j + 1$, and audited the Baire-category and Borel-style $C^\infty$ convergence step.
