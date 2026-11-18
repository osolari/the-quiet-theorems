---
name: quiet-theorems-post
description: Build and publish a complete post for The Quiet Theorems (formerly Probability Notes): PDF source and A4/screen PDFs, Substack article, notebook, X posts, Overleaf zip and GitHub Pages, in the the-quiet-theorems repo.
---

# The Quiet Theorems: building a full post

The series: theorems from probability, statistics and machine learning that deserve to be better known, one a week, stated with minimal conditions, proved in full and checked in code. Formerly *Probability Notes*: No. 00 first appeared under that name on 9 Nov 2026 and was reissued in place as *The Quiet Theorems No. 00* on 18 Nov 2026. Every post, No. 00 included, is *The Quiet Theorems No. NN* with file prefix `qt` (`meta.json` `series`, `prefix`). No. 00's Substack URL keeps its original slug (`probability-notes-no-00-hoeffdings`); never change a published slug, it would break links.

Reference: No. 00, Hoeffding's covariance identity, published on Substack 9 Nov 2026 (https://omidsolari.substack.com/p/probability-notes-no-00-hoeffdings); its files are `docs/posts/00-hoeffding/` and its published package is archived there as `qt-00-hoeffding.zip` (the first edition's `pn-00-hoeffding.zip` is in git history). Every post must match it in structure, tone, rigour, formats, packaging and links. British English, no em-dashes, terse.

## 0. Where things are

- **Repo**: https://github.com/osolari/the-quiet-theorems. On the author's Mac it is `~/workspace/projects/the-quiet-theorems` with remote `git@github-personal:osolari/the-quiet-theorems.git` (the `github-personal` SSH host alias is required for this repo). Commit with the identity already set in the repo's git config; never add the AI agent as a co-author. Site: https://osolari.github.io/the-quiet-theorems/. Read `docs/DEVELOPING.md`, `STANDARD.md` and `docs/POST_GUIDE.md` first (the top-level `README.md` is for readers); the guide is the step-by-step procedure and wins over this summary on details.
- **Backlog doc** (live, ranked, status dropdowns, draw log): https://claude.ai/artifact/4i9oRaXXahj9CRiEAvSVUH ; snapshot in `BACKLOG.md`. Take the highest-ranked Queued topic unless told otherwise; respect noted dependencies (e.g. SURE needs Stein's lemma).
- **Substack**: https://omidsolari.substack.com (byline "Omid Solari").
- **claude.ai Project "The Quiet Theorems"**: read-only copies of the No. 00 reference (`reference/`); the repo is the source of truth, no handoff packages.
- If the repo is not in the session, ask the user to connect `~/workspace/projects`; never rebuild the skeleton from memory.

## Sessions and the repo

- **One Claude session per post.** Project-level work (skeleton, scripts, Makefile, site, this skill and the guide) happens in a separate development session; a post session changes only `docs/posts/NN-slug/`, the post's rows in `docs/DEVELOPING.md` and `BACKLOG.md`, its entry in the `README.md` Posts list at publication, and the backlog doc. If a post needs a change to shared files, note it as an open point for the development session rather than making it.
- **The Mac folder is the source of truth**: `~/workspace/projects/the-quiet-theorems` (connect `~/workspace/projects` to the session). Start every session with `git status` and `git log --oneline -3` there; never work from an older copy.
- **Where to run what.** Edit and commit directly in the Mac repo. The session's shell there is a sandboxed Linux VM: it can read and write the repo and run `git add/commit`, but cannot reach GitHub (no `~/.ssh`, no port 22) and lacks TeX, pandoc's full toolchain and Jupyter. Only the steps that need those (`make qa/pdfs/formats/zip/site`, `verify`) run in the cloud workspace, and only their outputs come back: copy the current Mac `HEAD` to the cloud one way (`git bundle create .xfer/mac.bundle main` on the Mac, stage it, wait until `git bundle list-heads` on the staged copy shows the Mac's `HEAD` hash, then `git fetch <bundle> main:refs/remotes/mac/main && git reset --hard mac/main`), run the step, and write the changed output files back into the Mac repo with `device_commit_files` (with `expectedMtimeMs` from a fresh stage, so a file edited on the Mac in the meantime is not overwritten). Commit on the Mac only; never commit in the cloud clone or pull anything back with git. `.xfer/` is git-ignored. Git in the Mac folder needs delete permission (lock files); request it once for the connected projects folder.
- **Pushing is the author's job**: from the Mac, `git push origin main` (via the `github-personal` alias). The session ends by stating the exact command. Never force-push without saying why and using `--force-with-lease=main:<expected hash>`.
- **One session owns a live post.** Only one session at a time may change a given Substack draft or published post; say which session owns it. Before any change in the editor, reload the draft and confirm it has not changed since you last saw it (for example, the `updated_at` of `GET https://omidsolari.substack.com/api/v1/drafts/<draft_id>` is unchanged); if it has, reload and re-read before editing.
- **Commits**: use the identity already set in the repo's git config, unchanged; never add the AI agent as a co-author (no `Co-Authored-By`, `Claude-Session` or other attribution trailers).

Repo layout (do not change it):

```
skeleton/                 SAIM blog template v1.2 + series layer, shared by every post
skeleton/new-post/        starter files for `make new`
docs/posts/NN-slug/       ALL issue-specific files
docs/POST_GUIDE.md        full procedure
scripts/                  assemble.sh tex2md.py figures.py make_notebook.py verify_formats.py
                          build_site.py publish_pages.sh wlen.py
.github/workflows/pages.yml   builds the site on push to main, deploys to gh-pages
docs/DEVELOPING.md        layout, commands, toolchain, Pages, status table of all posts
README.md                 reader-facing: what the series is, published posts, how to run the checks
BACKLOG.md STANDARD.md requirements.txt (pinned) Makefile
```

Never edit `skeleton/saim-blog.cls`, `skeleton/shared/brand/*`, other `skeleton/shared/components/*`, `Makefile`/`latexmkrc`/`main-screen.tex`/`people.tex` in the skeleton. `shared/components/math.tex` (appended notation) and `theorems.tex` may only gain macros, never change existing ones; record additions in `STANDARD.md`.

## 1. Per-post files: what goes where

| File | Source | Rule |
|---|---|---|
| `main.tex` | hand | skeleton in section 2 |
| `project.tex` | hand | title = name of the result; subtitle = claim in words; `\ProjectIssue{No. NN}` (two digits); reading time ≈ words excl. code / 230; 4 to 6 substantive subject tags (not "derivations"); date; keywords incl. the result's name. Author bio block, `\ProjectAuthorPostnominal{, Ph.D.}` and empty `\ProjectLinks` untouched |
| `references.bib` | hand | section 3 |
| `code/check.py` | hand | section 4 |
| `code/figures.py` | hand | matplotlib twin of each PDF figure, same order and meaning, palette constants; runs after check.py in the notebook namespace |
| `post.txt` | hand | section 5 |
| `meta.json` | hand | `issue`, `slug`, `series`, `prefix`, `package_frozen`, `status` (draft/accepted/published), `date`, `links` {x_post, substack, pages}, `substack` {url, published, revised (optional: ISO date of an in-place re-publication; `published` keeps the first date), audience, editor, draft_id, pdf_attachment, pdf_attached, images, byline, frozen} |
| `README.md` | hand | status, file map, published-links table, open points, references |
| `pdf/qt-NN-slug.pdf`, `pdf/qt-NN-slug-screen.pdf` | `make pdfs` | never hand-made |
| `qt-NN-slug.zip` | archived at publication | the published Overleaf package; `make zip` copies it (`package_frozen: true`) |
| `substack/article.md` | `make formats` draft, then hand-finished; frozen when published | Substack house style (section 5a) |
| `substack/<slug>-figure.png` (`-N.png` if several) | `make formats` | TikZ pictures inside `figure` environments, in order; uploaded to Substack |
| `notebook.ipynb` | `make formats` | executed; title, TL;DR, Result, check list, check.py by `# N.` sections, figures |

Never edit generated files: fix the source (or the script, for every post) and regenerate. Exception: `substack/article.md` is hand-finished after drafting and frozen on publication (`meta.json` `substack.frozen: true`; `make formats` then skips it and its figures).

## 2. main.tex skeleton (fixed order, none dropped or renamed)

Preamble exactly as `skeleton/new-post/main.tex`. Then:

1. `\maketitle`, then `tldr`: three plain sentences (familiar fact; the result, attributed to originator with year; what it means).
2. `\SecSetup`: probability space, symbol table (`\SAIMTableHead`, booktabs, `\small`), numbered `assumption`s, one sentence noting when a commonly quoted condition is stronger than needed, definitions of words used later.
3. `\SecResult`: one `mainresult` box holding the theorem `[Originator, Year]`; equivalent or variant forms as remarks with one-line proofs.
4. `\SecProof`: lemmas first (with proofs), then `\begin{proof}[Proof of \cref{thm:main}]` in `\step{...}` paragraphs. Every interchange of limit/integral/expectation/derivative gets an `\interchange{...}` paragraph stating the dominating function or Tonelli bound and joint measurability. Spell out product-space constructions and why cross terms factorise. Optional "Alternative route (sketch)." paragraph.
5. `\SecInsight`: `enumerate` of 2 to 4 bold-led items (what it says; comparison; role of the structure; sign or equality cases), then one `pullquote`.
6. `\SecUses`: one opening sentence on how the consequences follow; each consequence a `\subsection` with a precise statement and a proof (state any extra condition).
7. `\SecExample`: one fully explicit computation (prefer a counterexample or extreme case), a table, and a TikZ figure in `figure[tbp]` using palette colours (Primary, Secondary, Warning, Rule, RuleDark, Ink, Muted) with an informative caption, referenced via `\cref`. Only pictures inside `figure` are exported (to `substack/`). References and citations inside a figure (`\cref`, `\eqref`, `\citet`) resolve from the A4 build; the export fails on anything unresolved or on "??" in the rendered figure, so never work around it by deleting the reference.
8. `\SecCheck`: one sentence on the method per row; Case / Exact / Numerical table; exact values not proved in the PDF carry a dagger citing the source and "not proved here"; prefer exact arithmetic to Monte Carlo; end with `\paragraph{Code.}` pointing to `\cref{lst:check}` and `python3 code/check.py`.
9. `\SecNotes`: originator history only: who, when, original title (with translation if not English), what the original contains, how it reached a wide audience. Then `\bibliographystyle{plainnat}` and `\bibliography{shared/bibliography/references}` (no `\nocite` padding).
10. Author card, exactly:
```
{\let\SAIMplainauthors\ProjectAuthorsPlainDisplay
 \renewcommand{\ProjectAuthorsPlainDisplay}{\SAIMplainauthors\ProjectAuthorPostnominal}%
 \postauthorcard}
```
11. `\clearpage\appendix\section{Code}` and
`\lstinputlisting[style=python,basicstyle=\ttfamily\footnotesize\color{Ink},caption={Numerical check (\texttt{code/check.py}).},label={lst:check}]{code/check.py}`.

Conventions: sections unnumbered; refer with `\cref` only, never to sections by number. Label lemmas, corollaries, remarks with their type (`\label[lemma]{...}`; the class loads cleveref before amsthm). `\interchange`, never `\justify` (ragged2e). Notation: capitals for random variables, F_X, F_{X,Y}, \bar F_X, f_X, Z/\varphi/\Phi, copies X_1, X_2, `\E \Prob \Var \Cov \Corr \ind{} \dd \eqd \indep \iid \Normal \Unif \Expo`, `\dd x` at the end of integrals. Display long formulas with `aligned`.

## 3. Names, credit, references

- Prose names only the originators of the post's result. Everyone else is credited by citation where their work is used (`\citet`, `\citep`); side results are named descriptively ("rank correlation", "copula bounds", "association inequality"). Standard tool names (Cauchy–Schwarz, Fubini–Tonelli, Jensen) are fine.
- Unproved facts: `\citep[not proved here; see][]{key}`.
- References: peer-reviewed papers, books, monographs, theses, arXiv only; never X posts, blogs, newspapers. Every work whose definitions, proofs or results are used is listed. Check each entry (authors, original-language title, venue, volume, number, pages, year) against a primary record via web search; list details verified only through secondary sources as open points.

## 4. code/check.py

Docstring "The Quiet Theorems No. NN: numerical check.", what it prints, minimum and tested versions, run command. Lines ≤ 60 characters. Top-level sections start `# N. ...` (or `# 1-2. ...`); the notebook is split there. One labelled print per table number. Exact arithmetic (fractions) where possible, quadrature otherwise. The table copies the output digit for digit.

## 5. The X post (X Premium)

Weighted length: code points 0-4351, 8192-8205, 8208-8223, 8242-8247 count 1; everything else (minus U+2212, ≤, ∬, subscript digits) counts 2; a URL or `[link]` counts 23. Check with `make tweets` (`scripts/wlen.py`).
- `post.txt` is one X Premium long post, with the post's plot attached (`substack/<slug>-figure.png`; the first figure if there are several). Line 1: `<Title> (The Quiet Theorems No. NN): [link]`. Line 2: a one-sentence hook on what the plot shows. These two lines are the lead: at most 280 weighted, so the lead and the plot appear before X's "Show more". After a blank line: "Originator (Year) showed that", the formula on its own line, the weakest condition and what the symbols are; then the meaning in words and the familiar fact it sharpens; then one consequence with its attribution. The link appears only on line 1. Aim for 600 to 1,500 weighted in total (hard limit 25,000).
- Every symbol labelled in the plot is defined in the post's text, preferably in the hook line.
- `make tweets` fails if line 1 lacks the link, the lead exceeds 280, the total exceeds 25,000 or the plot is missing; it prints the file to attach.
- Plain text, Unicode maths, no hashtags, emoji or @-mentions. `[link]` becomes the post's Substack URL only at publication.

## 5a. Substack article (house style of the published No. 00)

- Head: `# The Quiet Theorems No. NN: <Title>`, italic subtitle, then `Published <date>: <url>` once published.
- TL;DR blockquote, then `[PDF attachment: *The Quiet Theorems No. NN: <Title> (PDF)*. Full proofs, references and the numerical-check code.]`; in the editor this becomes the A4 PDF file block right after the TL;DR.
- Same eight sections as the PDF; no author card, no appendix. No tables (Substack has none): symbol table and check table become numbered lists ("Case. Exact x; numerical y.").
- Result heads in bold, a kind numbered only if there are several, each kind on its own counter ("**Theorem (Hoeffding, 1940).**", "**Lemma.**", "**Corollary 1** (Lehmann, 1966)**.**"); proof steps "**Step k: name.**"; "*Justification (...).*"; ∎.
- LaTeX maths in `$...$` / `$$...$$`; only referenced equations numbered, typed `\qquad (k)`; `\,\mathrm{d}x` for differentials.
- Pull quote as a bold blockquote followed by "(pull quote)"; figure as `![caption](<slug>-figure.png)` plus italic caption.
- Numerical check: method sentence, numbered list, "**Code.** Every number above is printed by the script below (Python 3, NumPy, SciPy); its docstring gives the requirements.", full `check.py`, "**Output:**" with its exact output.
- Author–year citations in text (up to three authors in full, then "et al."); `### References` at the end, alphabetical: `Surname, I. (Year). Title. *Journal*, vol(no), pages.` The PDF keeps numeric citations.

## 5b. Substack: draft before approval, publish after

Two stages: an unpublished draft is part of every package (before approval); publishing happens only after approval, on the author's explicit word.

**Create the draft (after QA passes, before delivery).** Load the `built-in-browser` skill first, then work in the built-in browser, where the author is already signed in to https://omidsolari.substack.com. New post: title `The Quiet Theorems No. NN: <Title>`, the subtitle, then the finished `substack/article.md` pasted section by section (LaTeX blocks for display maths, inline LaTeX for inline maths). Drag the A4 PDF (`pdf/qt-NN-slug.pdf`) in right after the TL;DR in place of the `[PDF attachment: ...]` line (there is no file button; dragging creates a file block, and the block's "Replace" swaps the file). Upload each `substack/<slug>-figure*.png` at its place with its caption. Exactly one subscribe box ("Thanks for reading! Subscribe for free..."), at the very end of the post; remove any other that the editor or a template inserts. Audience everyone. **Never press Publish.** Record `substack.editor` (the editor URL) and `substack.draft_id` in `meta.json`; leave `links.substack` and `substack.url` empty (the editor link is private and never goes on the site). If the browser is unavailable or Substack refuses an action (sign-in wall, upload error, HTTP 409), do what can be done, say exactly what failed, and list it as an open point instead of stopping.

**Publish (after approval, only when the author says so).** Reload the draft first (never edit one draft in two browsers or tabs: the stale one gets HTTP 409 and Publish fails silently), check the preview, publish (or, for a live post, "Update"). The "may be truncated in some email clients" banner is only a warning. The publish or update click can close its dialog without publishing: before recording anything, confirm that the public post (`https://omidsolari.substack.com/p/<slug>`, or `GET /api/v1/posts/<slug>`) shows the new title and body, and, if the network log is visible, that the publish request returned 200. Then record in `meta.json`: `links.substack` and the rest of the `substack` block (url, published time, audience, attached-PDF URL, which build was attached, image URLs by file name, byline), set `frozen: true` (for an in-place re-publication also set `substack.revised`), add the `Published <date>: <url>` line to the article head, and archive the published package as `docs/posts/NN-slug/qt-NN-slug.zip` with `package_frozen: true`.

## 6. Commands (in order)

```sh
make new P=NN-slug       # start the post (meta.json gets issue and slug)
make check P=NN-slug     # numbers for the table
make qa P=NN-slug        # A4+screen build, zero warnings/boxes/undefined, Type 1 fonts, X post checks
make pdfs P=NN-slug      # PDFs into docs/posts/NN-slug/pdf/
make formats P=NN-slug   # substack/<slug>-figure.png, substack/article.md draft, notebook.ipynb (executed)
make verify P=NN-slug    # article links, PDF line, Output == check.py, notebook == check.py, meta.json
make zip P=NN-slug       # dist/qt-NN-slug.zip (Overleaf: main.tex A4, main-screen.tex screen, PDFs in pdf/)
make all                 # qa + verify for every post
make site [SITE_ALL=1]   # site/ preview (article, PDFs, notebook, LaTeX source, Substack/X links; no zip); drafts only with SITE_ALL=1
make pages [PUSH=1]      # commit site/ to the gh-pages branch (orphan); PUSH=1 pushes
```

QA gate also includes: `make site SITE_ALL=1` and open `site/posts/NN-slug/index.html` (article maths rendered, figure shown, PDF and notebook links resolve, Substack and X links absent or blank but never broken), and say in the delivery that the page was checked; render every PDF page to PNG and look (`mainresult` not split, author card not orphaned (cut text, never touch the template), figure labels clear, listing not wrapping, cross-reference names right); read `substack/article.md` rendered once (rebuild the notebook after hand-finishing it); unzip `dist/qt-NN-slug.zip` into an empty folder and run `make`; proofread for overclaims (every claim proved or flagged, minimal conditions, correct equality cases).

## 7. Links and status to update (all must agree)

| Place | Draft | Accepted | Published |
|---|---|---|---|
| `meta.json` status | draft (+ `substack.editor`, `substack.draft_id`) | accepted | published (+ links and the `substack` block, frozen) |
| post `README.md` | status row, open points | status | status + Published links table |
| `docs/DEVELOPING.md` Posts table | add row | status | status |
| `README.md` Posts list (readers) | (none) | (none) | add entry: title, date, one-sentence claim, links |
| `BACKLOG.md` | Drafted (No. NN) | Accepted (No. NN) | Published (No. NN) |
| backlog doc | Status dropdown Drafted, Draw log row | update row | Status Posted, links in row |
| Substack post | draft created (editor link) | draft, unchanged | published with the PDF attached |
| Pages page | checked locally (`make site SITE_ALL=1`) | `make site` checked; live once the author pushes `main` | live; `links.pages` recorded |
| `post.txt` | `[link]` | `[link]` | the Substack post URL |

The site shows only accepted and published posts; its index and footer link the Substack publication, each card and page the post's Substack article; the Overleaf zip is not on the site. Commit after each status change, never adding the AI agent as a co-author, then ask the author to push (see "Sessions and the repo").

## 8. Workflow

Phased, one consolidated approval gate per post. Before the gate the session does, without being asked: the full QA (section 6, including the site preview), the zip and its clean-unzip build, and the unpublished Substack draft (section 5b).

**Delivery** (one message): the zip, both PDFs, the finished `substack/article.md` with its figures, the notebook, the X posts, and the open points (unverified reference details, unproved facts, layout trade-offs, anything the browser could not do). It must state, for each of these two, either "done" with the link or why not:
- **Substack draft**: "done", with the editor link, or what failed;
- **Pages page**: "done: checked locally with `make site SITE_ALL=1`" (it goes live only after approval and the author's push), or what failed.

Then wait for approval.

**On approval**, without further prompting:
1. Set `accepted` in `meta.json`, the post `README.md`, the `docs/DEVELOPING.md` Posts table, `BACKLOG.md` and the backlog doc.
2. `make site` (accepted and published posts only) and check the post's page again.
3. Commit; never add the AI agent as a co-author.
4. Give the author the push command (`cd ~/workspace/projects/the-quiet-theorems && git push origin main`) and say that pushing `main` deploys the Pages site through the workflow; once it is live, record `links.pages` (`https://osolari.github.io/the-quiet-theorems/posts/NN-slug/`).
5. Only on the author's explicit word to publish: publish the Substack draft (section 5b), archive the zip, freeze the article, fill `meta.json` `links` and the `substack` block, replace `[link]` in `post.txt` with the Substack URL, rerun `make tweets`, set `published` everywhere in section 7 (including the `README.md` Posts list), commit again and give the push command. Posting on X is the author's, unless they ask the session to do it: `post.txt` as one post with `substack/<slug>-figure.png` attached; record `links.x_post`.
