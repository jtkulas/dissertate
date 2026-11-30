# dissertate

A Quarto book and profile-based PDF rendering workflow for dissertations and theses.

## Collaboration and final rendering

The `.qmd` chapters remain shared between collaboration and submission rendering:

- `quarto preview` renders the HTML collaboration book.
- `./scripts/render.sh minnesota` renders an institution-formatted PDF.

The HTML book is kept separate from institutional PDF presentation. Institute requirements are described by YAML profiles instead of duplicated in chapter content.

## Repository structure

- `_quarto.yml`: shared Quarto book structure and HTML format
- `dissertation.yml`: manuscript metadata such as title, degree, department, committee, and front matter
- `profiles/`: institutional formatting profiles
- `_quarto-pdf.yml`: shared PDF format configuration
- `templates/latex/`: institution-specific LaTeX partials
- `scripts/render.sh`: profile-aware PDF rendering entry point
- `scripts/validate-profile.py`: basic profile validation

## Minnesota profile

The initial profile is at `profiles/minnesota.yml`. Its official-source reference is:

- https://drive.google.com/file/d/1-EFscAFvtZbJXyPkCs4OgPQ6IHrAJjEj/view

The source should be rechecked whenever the profile is used or maintained. This repository does not yet claim that an output has been approved by the University of Minnesota.

## Adding another university

1. Obtain the current official graduate-school formatting guide.
2. Copy `profiles/minnesota.yml` to `profiles/<institution>.yml`.
3. Record the official source URL and review date.
4. Update layout, page numbering, and front-matter settings.
5. Add institution-specific LaTeX partials when a profile needs structure beyond the shared YAML settings.
6. Run `python3 scripts/validate-profile.py` and `./scripts/render.sh <institution>`.

## Requirements

- Quarto
- A working PDF/LaTeX installation
- Python 3 and PyYAML for profile validation

## Useful links

- MSU doctoral students: https://montclair.edu/graduate-students/doctoral-students/
- Quarto thesis examples: https://github.com/Jupyter4Science/awesome-quarto-thesis
