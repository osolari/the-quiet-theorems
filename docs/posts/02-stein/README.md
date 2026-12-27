# The Quiet Theorems No. 02: Stein's lemma

E[Z g(Z)] = E[g'(Z)] for Z ~ N(0,1) and every g that is the integral of its derivative with E|g'(Z)| < ∞ (Stein, 1981); only the standard Gaussian satisfies it for all bounded g with a bounded continuous derivative (Stein, 1986).

| Field | Value |
|---|---|
| Status | Draft, awaiting approval (26 Dec 2026) |
| Backlog rank | 16 (drawn for the arc Stein's lemma, No. 02 → SURE, No. 03 → Tweedie's formula, No. 04) |
| Package | `dist/qt-02-stein.zip` (`make zip P=02-stein`; not archived until publication) |
| PDF | [A4](pdf/qt-02-stein.pdf) (12 pp.), [screen](pdf/qt-02-stein-screen.pdf) (14 pp.) |
| X post | [`post.txt`](post.txt) (one long post: lead 270 / 280, total 1100; attach `substack/stein-figure.png`) |
| Substack article | [`substack/article.md`](substack/article.md) (hand-finished), figure [`stein-figure.png`](substack/stein-figure.png) |
| Notebook | [`notebook.ipynb`](notebook.ipynb) (executed) |
| Metadata | [`meta.json`](meta.json) (status, links, Substack details) |

## Published links

Keep in sync with `meta.json` `links`.

| Where | Link |
|---|---|
| Substack post | (draft only; editor link in `meta.json`) |
| X post | (not yet posted) |
| Pages article | (after approval and push) |

## What changed from the skeleton's `% DRAFT` text

- **Part (i), condition.** "Absolutely continuous" is now "absolutely continuous on every bounded interval": g(z) = z² satisfies the lemma but is not absolutely continuous on all of R. E|Zg(Z)| < ∞ is proved, not assumed, and so is g(z)φ(z) → 0.
- **Part (ii), attribution.** The skeleton credited the converse to Stein (1972). That paper contains the differential equation (2.12) and the formula (2.13), p. 586, but no statement of the characterisation; the explicit statement is in Stein (1986), p. 21. The theorem is now headed "Stein, 1981, 1986", and the Notes explain the 1972 root.
- **Part (ii), condition.** The assumption E|W| < ∞ is dropped: it follows from the test g = arctan. The alternative proof shows that sines and cosines alone suffice when E|W| < ∞.
- **Subtitle.** "Holds for every function it makes sense for" was false: g = 1{z > 0} has E g'(Z) = 0 but E[Zg(Z)] = φ(0). That jump is now the first worked example.

## Open points and decisions

1. **Stein (1981) not read in the original.** Project Euclid shows a human check, and no other full text could be opened. Bibliographic details are from the Project Euclid record. The hypotheses of Lemma 1 are as quoted in arXiv:1304.1837, Lemma 9.2. To check: Lemma 1's wording and number.
2. **Stein (1972) checked only through a web reader's report on an open copy** (its summary and short quotations from the OCR text of pp. 583-590), not by reading the pages. That the paper does not state the characterisation rests on this report. To check: the equation numbers (2.12) and (2.13).
3. **Stein (1986) not read in the original.** The statement and page 21 are from Chen, arXiv:2104.08302, and a chapter of the IMS volume *Stein's Method: Expository Lectures and Applications* (2004); the bibliographic record is from two library catalogues.
4. Chernoff (1981) checked against its Project Euclid abstract (statement and equality case). Cacoullos (1982): record from Project Euclid; the argument as reproduced in arXiv:2003.01827. Liu, Lee and Jordan (2016): PMLR record and abstract.
5. **Substack draft out of date.** Draft 231069356 holds the text of commit 2fb39b7, before the edit below, with placeholders for the A4 PDF and the figure. The browser session reads files only from GitHub, so the text, PDF and figure are replaced together once this commit is pushed.
6. **Figure**, revised at the author's request (26 Dec 2026): grey scale for the continuous parameter a, full box, u up to 10 (was 4). The test function is now sin(uw)/u instead of sin(uw): with the old one the a = 1 curve grows like u and flattens the others on a wider axis. The grey level is linear in a^4, the order of the bound on the defect, because a linear scale made a = 0.8 to 1 look alike. Equation (11), its table, `check.py` and `figures.py` follow. This departs from the palette in `docs/POST_GUIDE.md`.
7. **Date** 28 December 2026 in `project.tex` and `meta.json` is a proposal.
8. The text names No. 03 (SURE) and No. 04 (Tweedie) as the next subjects; change both sentences if the order changes.
9. The development session's brief suggested Student t or a Gaussian mixture for the example; the mixture was used, because its defect has a closed form.
10. For the development session: `scripts/tex2md.py` drops the "Proof of the theorem" lead-in, turns (i)/(ii) items inside a theorem into a broken numbered list, converts a four-column table to bare values, and leaves LaTeX in figure captions. All were fixed by hand in the article.

## Checks, 26 Dec 2026

- `make qa`: 0 log issues, Type 1 fonts only; `make verify`: formats OK; the zip builds from a clean unzip with 0 log issues.
- `make site SITE_ALL=1`: page checked in a browser: 421 maths, 0 errors, figure shown, local links resolve, no Substack or X post link.
- Independent check with separate grid code (not in the repository): the bounds of the Stein-equation lemma on 200 random h, the two one-dimensional bounds and the variance bound on 200 random g, and |D_a(u)| ≤ a⁴u²/3 all hold.

## Edit, 26 Dec 2026

Proofread of the whole text at the author's request. Corrections of substance:

- Setup: the conditions g(z)φ(z) → 0 and E|Zg(Z)| < ∞ were called "stronger than needed"; they are redundant, since A1 implies them. Only smoothness is stronger than needed.
- Setup: "everything below comes from" φ' = -zφ was too strong; now only the identity is said to rest on it.
- Worked example: "disappears at rate a^4" claimed more than the upper bound proves; now "at least as fast as a^4".
- SURE sentence: now says that σ² is known, and that each g_j satisfies the corollary's conditions.
- Insight 2: g(w) = w is marked as unbounded, so it is not itself in the test class.
- Notation: the score is ρ (as in No. 01), so that s is only sqrt(1 - a²); the integration variable in the tail lemma is t.

The other edits are to wording only.

## References

Stein (1972, 1981, 1986); Chernoff (1981); Cacoullos (1982); Liu, Lee and Jordan (2016). Full entries in [`references.bib`](references.bib).
