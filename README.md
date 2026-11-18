# Inside Dynamic Graph Storage — complete LNCS project

**Author:** Chirag Dabhere

Files:
- `report.tex`: full editable LaTeX source (author name updated)
- `references.bib`: complete bibliography for numeric citations
- `graph_neighborhood.pdf`, `reported_inserts.pdf`: report figures
- `report.pdf`: compiled 15-page report with numbered citations and DOI hyperlinks

## Overleaf
1. Upload this ZIP as an **Upload Project**.
2. Set `report.tex` as the main file (Menu → Main document).
3. Use pdfLaTeX. Bibliography backend is **Biber** (`biblatex` in `report.tex`).
4. Recompile from scratch if citations initially show as unresolved.

## Local compilation
Run from the project directory:
```
pdflatex -interaction=nonstopmode report.tex
biber report
pdflatex -interaction=nonstopmode report.tex
pdflatex -interaction=nonstopmode report.tex
```

Citation keys such as `su2025` occur *inside the LaTeX source only*; they resolve to numbered references such as `[1]` in the compiled PDF. Each bibliography DOI links to the original paper.
