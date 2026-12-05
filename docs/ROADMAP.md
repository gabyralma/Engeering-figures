# Roadmap of engineering figures

| # | Figure | Tool chain (open source) | Status |
|---|---|---|---|
| F1 | PFD / simplified P&ID (3-bed VPSA; S-TVSA DAC unit), ISO 10628-2 / ISA-5.1 symbols | matplotlib symbol library or pyflowsheet; final polish in Inkscape | planned |
| F2 | Cycle schedule (Gantt) + P(t), T(t) | matplotlib, same step table as the model | planned |
| F3 | 1D column model: breakthrough + axial profiles at cyclic steady state; packed bed vs monolith channel | SciPy finite volumes (method of lines, flux limiter, BDF) | planned |
| F4 | Pareto fronts: purity–recovery, energy–productivity per m3 | pymoo NSGA-II around F3 | planned |
| F5 | Contactor design maps: ΔP/L, mass-transfer zone, productivity per volume | NumPy correlations (this package) | started (Fig. 8b) |
| F6 | Unit-cell flow fields: square channel vs gyroid (velocity, pressure, permeability) | lattice-Boltzmann (XLB or own NumPy code) or OpenFOAM | planned |
| F7 | Dimensioned 3D renders: honeycomb, laminate, gyroid, hollow fibres | NumPy + scikit-image marching cubes + PyVista; or CadQuery | planned |
| F8 | Materials gallery: frameworks (IZA, CoRE MOF CC BY subset) and amines | ASE/pymatgen, RDKit | planned |

Validation (SI): reproduce one published breakthrough curve and one published ΔP data set before using the model for figures.
