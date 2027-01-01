# LaTeX manuscript

This directory contains the typeset research manuscript and its reproducible source.

## Files
- `main.tex`: article source, including the study-design diagram and cell-level result plots.
- `references.bib`: BibTeX bibliography.
- `Makefile`: local build and cleanup commands.

## Build locally
Install TeX Live with the packages used by the source, plus `latexmk` and BibTeX. From the repository root:

```bash
make -C paper
```

The output is `paper/main.pdf`. Clean auxiliary files with `make -C paper clean`.

A GitHub Actions workflow compiles the PDF after manuscript changes and uploads it as the `exploratory-research-manuscript` artifact. The workflow removes nonessential PDF metadata and retains the title, author, and subject fields. The AI-assistance disclosure in the manuscript remains part of the research record.

## Manuscript presentation
The manuscript uses first-person singular where the author describes their own research actions. It includes:
- the balanced 4 × 3 × 2 repeated-generation design diagram;
- the observed primary annotation distribution;
- a 24-cell plot of mean within-cell TF–IDF cosine similarity;
- a 24-cell plot of mean response length with within-cell standard-deviation bars;
- descriptive tables for response length, lexical similarity, and keyword-screen matches.

The cell-level plots use the row order and values in `results/tables/textual_stability_by_cell.csv`. They are descriptive visualisations, not inferential tests.

## Status
This is an exploratory research manuscript in preparation, not a peer-reviewed or published paper. The source reports the single-model scope, retrospective/non-preregistered design, one-human-annotator limitation, all-denial categorical outcome, and limits of lexical similarity and keyword screening.

Before formal submission, complete the outstanding independent human annotation review, decide on raw-response data access, run the analysis in a clean environment with pinned dependencies, confirm author declarations, and adapt the manuscript to the selected venue.

## Author metadata
Confirm the spelling and preferred publication name, affiliation wording, email, and ORCID (if any) before submission. No DOI, journal, conference, acceptance, or publication claim is included.
