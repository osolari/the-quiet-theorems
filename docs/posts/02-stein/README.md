# The Quiet Theorems No. 02: Stein's lemma

Status: **skeleton only**, set up 26 Dec 2026 by the development session. The post session owns everything in this folder from here.

E[Z g(Z)] = E[g'(Z)] for Z ~ N(0,1), and only the standard Gaussian satisfies it (Stein, 1972, 1981).

## Why this topic now

Backlog rank 16, drawn ahead of SURE (rank 2) by the author's choice on 26 Dec 2026 to run the arc **Stein's lemma (No. 02) → SURE (No. 03) → Tweedie's formula (No. 04)**. SURE and Tweedie rest on this identity, so later posts can cite No. 02 for it instead of re-proving it. Keep that in mind when choosing what goes in Uses: point forward to SURE and Tweedie in a sentence each, but leave their full treatment to their own posts.

## What is in place

- `project.tex`: title, subtitle, issue, tags, keywords. Date and reading time are still placeholders.
- `main.tex`: the skeleton with a draft TL;DR, assumption and two-part theorem (identity; Gaussian characterisation). Everything marked `% DRAFT` is a starting point, not a checked statement.
- `meta.json`: issue 02, slug `stein`, status `draft`.
- Still template stubs: proof, insights, uses, example, check, notes, `references.bib`, `code/check.py`, `code/figures.py`, `post.txt`.

## For the post session

Follow `skills/quiet-theorems-post/SKILL.md` and `docs/POST_GUIDE.md` end to end. Points specific to this post:

1. **Statement and minimal conditions.** Check part 1 against Stein (1981), *Annals of Statistics* 9(6), Lemma 1 (absolutely continuous g, E|g'(Z)| < ∞; show that E|Z g(Z)| < ∞ follows, via Fubini and ∫_x^∞ z φ(z) dz = φ(x)). Check part 2 against Stein (1972), *Proc. Sixth Berkeley Symposium* 2, and choose the test class for the converse (bounded g with bounded continuous derivative, via the Stein equation g' − w g = h − E h(Z) for bounded continuous h) so that the proof in the PDF is complete. Say where the commonly quoted "smooth g" condition is stronger than needed.
2. **References** (primary sources only, verified against publisher records): Stein (1972), Stein (1981); for the multivariate form and its use in estimation, consider Stein (1981) itself. Anything else (Chen, Goldstein and Shao for Stein's method) only if cited for a specific claim.
3. **Uses** (each with a statement and proof): the multivariate identity E[(X − μ) g(X)] = Σ E[∇g(X)] for X ~ N(μ, Σ); Gaussian moments (E Z^{2k} = (2k − 1)!! by induction); the Gaussian Poincaré inequality or Price's theorem as a one-step consequence if the proof stays short; one sentence each pointing to SURE (No. 03) and Tweedie (No. 04).
4. **Example and figure**: make the characterisation visible, e.g. the Stein discrepancy E[W g(W) − g'(W)] for a family of non-Gaussian W (Student t with ν degrees of freedom rescaled to unit variance, or a Gaussian mixture) against a fixed g, going to 0 as W approaches N(0,1). Full box, black axes; colours steelblue, forestgreen, black, crimson, goldenrod.
5. **Numerical check**: exact values in rational arithmetic where possible (polynomial g against Gaussian moments), quadrature otherwise.
6. **Housekeeping at delivery**: set this topic to Drafted in `BACKLOG.md` and the backlog doc, add the Draw log row, add the row in `docs/DEVELOPING.md`'s Posts table, and set the date in `project.tex` and `meta.json` to the planned publication day.
