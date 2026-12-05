# Engineering figures — structured CO₂ sorbents review

Reproducible scripts and source data for the engineering figures of the review
*Structured CO₂ sorbents: materials, contactors and performance per unit volume* (in preparation).

Every figure is generated from code in `scripts/`, using functions in `src/sorbentfig/` and the
tables in `data/source/`. No figure is drawn by hand, and no value is typed into a plot.

## Contents

| Folder | What it holds |
|---|---|
| `src/sorbentfig/` | Small Python package: density bases and volumetric uptake, pressure-drop correlations (Ergun, laminar channels), later the 1D column model |
| `scripts/` | One script per figure (`figNN_*.py`), writing SVG to `figures/` |
| `data/source/` | Source data for each figure; tables derived from the review's literature extraction are added once the review is submitted |
| `tests/` | Checks of the correlations against hand calculations and published data |
| `docs/` | Roadmap of the engineering figures and the conventions used |

## Quick start

```bash
conda env create -f environment.yml
conda activate sorbentfig
pip install -e .
python scripts/fig08_contactors.py      # writes figures/fig08_contactors.svg
pytest
```

## Equations used (current)

- Packed bed: Ergun equation, ΔP/L = 150 μ(1−ε)²u/(ε³d_p²) + 1.75 ρ(1−ε)u²/(ε³d_p) (Ergun, *Chem. Eng. Prog.* 1952, 48, 89–94).
- Square channels and parallel plates, fully developed laminar flow: ΔP/L = 2 (fRe) μ u_ch / d_h², fRe = 14.23 and 24
  (Shah & London, *Laminar Flow Forced Convection in Ducts*, Academic Press, 1978, doi:10.1016/C2013-0-06152-X).

## Data provenance

Values in `data/source/` come from published articles; each row gives the article and the place
(page, table, figure, SI) where the value is found, and whether it is reported (R), derived (D) or modelled (M).

## Licences

- Code: MIT (see `LICENSE`).
- Data and figures: CC BY 4.0 (see `LICENSE-data`).

## How to cite

See `CITATION.cff`. A Zenodo DOI will be minted from a tagged release.
