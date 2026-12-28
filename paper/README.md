# LaTeX manuscript

This directory contains the typeset research manuscript.

## Files
- `main.tex`: article source, including study-design and outcome figures drawn with TikZ.
- `references.bib`: BibTeX bibliography.
- `Makefile`: local build and cleanup commands.

## Build locally
Install TeX Live with the packages used by the source, plus `latexmk` and BibTeX. From the repository root:

```bash
make -C paper
```

The output is `paper/main.pdf`. Clean auxiliary files with `make -C paper clean`.

A GitHub Actions workflow compiles the PDF and uploads it as a workflow artifact when manuscript sources change.

## Status
This is an exploratory research manuscript in preparation, not a peer-reviewed or published paper. The source reports the single-model scope, retrospective/non-preregistered design, one-human-annotator limitation, all-denial categorical outcome, and limits of lexical similarity and keyword screening.

Before formal submission, complete the outstanding independent human annotation review, decide on raw-response data access, run the analysis in a clean environment with pinned dependencies, confirm author declarations, and adapt the manuscript to the selected venue.

## Author metadata
Confirm the spelling and preferred publication name, affiliation wording, email, and ORCID (if any) before submission. No DOI, journal, conference, acceptance, or publication claim is included.
