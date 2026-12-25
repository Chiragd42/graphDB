# Inside Dynamic Graph Storage: Balancing Reads, Writes, and Concurrency

**Author:** Chirag Dabhere  
**Seminar:** Graph Database Management  
**Email:** st193059@stud.uni-stuttgart.de

This is the seven-section, streamlined literature-based seminar report centered on
Su et al., *Revisiting the Design of In-Memory Dynamic Graph Storage* (SIGMOD 2025).
It preserves the results and citations from the earlier approved report and does
not claim new experiments.

## Contents
- `report.tex`: main LaTeX document in Springer LNCS style.
- `references.bib`: BibLaTeX bibliography (Biber backend) with DOI links.
- `graph_neighborhood.pdf`: original conceptual figure.
- `reported_inserts.pdf`: chart redrawn from Su et al.'s Table 7.
- `make_chart.py`: optional Python chart source.
- `report.pdf`: compiled, linked PDF.

## Compile in Overleaf
Upload the ZIP as a new project, set `report.tex` as the main file, and choose pdfLaTeX.
The project uses Biber. Locally, compile with:

    pdflatex report.tex
    biber report
    pdflatex report.tex
    pdflatex report.tex

## Structure and revisions
The report now follows one central research question and seven main sections:
1. Introduction
2. Fundamentals of Dynamic Graph Storage
3. Existing Dynamic Graph Storage Systems
4. Experimental Methodology
5. Performance Analysis and Comparison
6. Discussion and Limitations
7. Conclusion

The table of contents shows only these seven headings. Technical subheadings
remain in the body. Read and write performance, concurrency, and batch updates
are discussed together where appropriate. The title page retains the author;
the contents and even-page headers do not show the author name.

The report is 15 PDF pages including title, contents, and references. Page count
is a result of the LNCS layout, not a requirement to fill pages. This remains a
reviewable seminar draft rather than an original experimental study.
