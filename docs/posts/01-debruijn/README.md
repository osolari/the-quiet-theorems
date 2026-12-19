# The Quiet Theorems No. 01: De Bruijn's identity

d/dt h(X + √t Z) = ½ J(X + √t Z) (de Bruijn; Stam, 1959).

| Field | Value |
|---|---|
| Status | Published 18 Nov 2026; revised edition 18 Dec 2026 (two wording changes in the setup, live post edited in place) |
| Backlog rank | 1 |
| Package | [`qt-01-debruijn.zip`](qt-01-debruijn.zip) (archived as published; `make zip` copies it) |
| PDF | [A4](pdf/qt-01-debruijn.pdf) (12 pp.), [screen](pdf/qt-01-debruijn-screen.pdf) (15 pp.) |
| X post | [`post.txt`](post.txt) (one long post: lead 270 / 280, total 1205; attach `substack/debruijn-figure.png`; rewritten 18 Dec 2026 to the X Premium standard: Y_t, Z and J defined for the plot, both bounds read off the plot, I-MMSE stated with its variables) |
| Substack article | [`substack/article.md`](substack/article.md) (hand-finished; frozen as published 18 Nov 2026), figure [`debruijn-figure.png`](substack/debruijn-figure.png) |
| Notebook | [`notebook.ipynb`](notebook.ipynb) (executed) |
| Metadata | [`meta.json`](meta.json) (status, links, Substack details) |

## Published links

Keep in sync with `meta.json` `links`.

| Where | Link |
|---|---|
| Substack post | https://omidsolari.substack.com/p/the-quiet-theorems-no-01-de-bruijns |
| X post | (not yet posted; `post.txt` carries the Substack URL) |
| Pages article | https://osolari.github.io/the-quiet-theorems/posts/01-debruijn/ |

## Open points and decisions

1. ~~Stam and Barron checked only via secondary sources~~ resolved 13 Nov 2026 against the originals. Stam (1959), *Information and Control* 2(2), 101–112: eq. (2.12) is dH(p_v)/dv = ½ I₀(p_v), v > 0, in differential form; Stam says (2.3) and (2.12) were communicated by de Bruijn to J. L. van Soest (Director of Physical Research, Netherlands Defence Research Council, who suggested the investigation), not to Stam. The Notes are corrected accordingly, without naming van Soest (credit rule). Barron (1986), *Annals of Probability* 14(1), 336–342: Lemma 1 (p. 338), "Entropy is an integral of Fisher informations", for any X with finite variance, proved on p. 339 from de Bruijn's identity (citing Stam and Blachman, 1965); the Notes now cite Lemma 1. Stam was read via the ScienceDirect open-archive text (OCR), Barron via the author's scan of the JSTOR copy; the Project Euclid page sits behind a CAPTCHA.
2. Stam cites the entropy power inequality as Shannon (1949), Theorem 15 (the book with Weaver); the post cites the 1948 paper, which contains the same theorem. Kept.
3. ~~Substack figure "(??)" label~~ resolved 13 Nov 2026: the label is now "≤ 1 (any X)" in PDF and PNG, and `scripts/figures.py` now resolves references from the A4 build and fails on "??" (commit 28f8696).
4. The optional "Alternative route" paragraph was dropped to keep the author card off an orphan page.
5. Proofread 18 Nov 2026 (PDF, article, posts): the TL;DR, insights and posts no longer call Fisher information itself the rate (the rate is half of it); the Gaussian-is-slowest claim is now restricted to inputs of a given variance; the Fubini bound in the score lemma is written out; the I–MMSE equivalence is stated as passing through Corollary 3 (PDF Corollary 9); Barron's Lemma 1 is described by its own content (entropy as an integral of Fisher informations); reading time 13 → 11 min (the article has the same length as No. 00's, 10 min); thread 2/2 now names all three of Guo, Shamai and Verdú and defines σ².
6. ~~File naming~~ resolved 13 Nov 2026: hyphens throughout (`qt-01-debruijn.zip`).
7. ~~Backlog doc status~~ resolved 13 Nov 2026: dropdown set to Drafted, draw log row updated (planned date 16 Nov 2026).
8. ~~Substack draft needs hand-finishing~~ resolved 13 Nov 2026: curly apostrophes, "Proof of the theorem" lead-in, Unicode figure caption, Barron Lemma 1 citation; notebook rebuilt from it.
9. ~~Date~~ resolved 18 Nov 2026: publication date 18 November 2026 in `project.tex`, `meta.json`, the PDFs and the backlog doc.
10. Substack draft created 18 Nov 2026, unpublished: https://omidsolari.substack.com/publish/post/225529600 (draft 225529600). Built from `substack/article.md` at 1f5d38e (254 inline and 17 display maths, all render in the editor without MathJax errors), A4 PDF attached after the TL;DR, figure uploaded with its caption, subscribe widgets placed as in No. 00, audience everyone. Publishing awaits the author's go-ahead.
11. Proofs expanded 18 Nov 2026 at the author's request: every lemma, the main proof and the three corollaries now give each computation and limit step explicitly (kernel derivatives and Γ moments; the density via Tonelli and the substitution; dominating constants for each derivative; both Jensen steps in the log bound; both Fubini swaps and Doob–Dynkin in the score lemma; the tails lemma by construction; the chain rule and the moment expansion for the integrable bound G; the Cauchy–Schwarz equality case via an open null set; absolute continuity in the sandwich; the tower property in the MMSE corollary; the I–MMSE change of variables; Bayes and the tower step in the worked example). The Proof section is now about 3.5 A4 pages against the standard's guide of 1 to 2; A4 9 → 12 pp., screen 11 → 15 pp. Reading time 11 → 18 min (PDF prose 1.76 times No. 00's, which is marked 10 min). Substack draft updated 18 Nov 2026 from GitHub at ba675a3: expanded text (436 inline and 25 display maths, all rendering without MathJax errors) and the new A4 PDF (406 466 bytes) after the TL;DR; still unpublished.
12. Substack: the second subscribe box (after the setup) removed from the live post 18 Nov 2026; one box remains, at the end. Edited in place, no email resent. The repository procedure now requires exactly one, at the end.

## Review, 18 Dec 2026

Full review of the published post at the author's request; walkthrough doc: https://claude.ai/artifact/Xvs9F6rQJoq5aqzS6kXu9A

- **Mathematics:** every lemma, step of the main proof, corollary and the worked example re-derived; no error and no unjustified interchange found.
- **Numbers:** `code/check.py` reproduces the table digit for digit (Python 3.13, NumPy 2.5.3, SciPy 1.18.1). An independent check with different code (closed forms written anew, a fixed grid of step 2e-4 instead of adaptive quadrature, posterior means computed directly rather than through the score) on X = ±1, Uniform(-1, 1) and Exponential(1) at t = 0.1, 0.5, 2 gives dh/dt - J/2 between 9e-11 and 1.6e-6 (the finite difference's error), 1/(σ²+t) < J < 1/t in every case, and J - (1/t - mmse/t²) at most 1.8e-6 in size. The figure's "Gaussian curve lowest" holds over the plotted range (smallest gap 5.7e-7, at t = 10^1.5).
- **Artefacts:** both PDFs rebuild from source with text identical to the committed ones; the notebook re-executes to identical output; the frozen article differs from a fresh conversion only by its hand-finishing; the site builds with all 461 maths and no broken local links; the live Substack post is unchanged since 18 Nov 2026 18:43 UTC and matches the repo (461 maths, the 406 466-byte A4 PDF, one subscribe box).
- **Development session (shared scripts):** `scripts/tex2md.py` lower-cases the first letter of a `\step{}` name ("fisher information", "cauchy-Schwarz" in the draft) and mangles TikZ caption maths ("t J(Y_(t))", "X = ± 1"). Both were hand-fixed in No. 01's article; fix them in the script before No. 02.
- **Revised edition, 18 Dec 2026 (approved by the author):** Setup now reads "In the proof of Theorem 1, Assumption A1 is used only to make h(Y_t) finite and to control the tails of log p_t; the corollaries also need σ². Finite variance is sufficient for the proof below; it is not shown to be necessary." Mirrored by hand in the frozen `substack/article.md`; date line "18 November 2026, revised 18 December 2026"; both PDFs, the notebook and the archived package `qt-01-debruijn.zip` rebuilt (clean unzip builds with 0 log issues; the package no longer carries `tweet.txt`, retired by the development session in 73066ac); `meta.json` `substack.revised` = 2026-12-18. Only the setup paragraph and the date line differ from the 18 Nov text. Live post edited in place with no new email: text on 18 Dec at 18:13 Pacific, then the attached A4 PDF replaced at 18:19 (`substack.pdf_attachment` updated).

## References

Stam (1959); Shannon (1948); Barron (1986); Guo, Shamai and Verdú (2005); Efron (2011). Full entries in [`references.bib`](references.bib).
