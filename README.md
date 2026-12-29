# Induced Gravity from a Counted-Vacuum Model

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24909221.svg)](https://doi.org/10.5281/zenodo.24909221)

This repository holds the paper and the reproducibility material for an induced-gravity test on a lattice, in the
spirit of Sakharov's induced gravity. The model is our own construction, the **Counted-Vacuum Model (CVM)**.

**Author:** Richard Benear (ORCID [0009-0000-2380-6822](https://orcid.org/0009-0000-2380-6822)). AI assistance (Claude, Codex) is disclosed in the paper.
**Status:** version 3.6 (2026-12-29). Version history is in [`CHANGELOG.md`](CHANGELOG.md).

## The claim, in one paragraph

On a lattice, each matter term is weighted by counting local tick rates (the lapse N). No gravity action is put in.
The response of the ground-state fluctuations of the counted matter fields then (1) predicts the static pull between bodies from the empty
vacuum and measurements on each body alone, with no fitted parameter; (2) carries gravitational waves at the speed of
light with one Newton constant and chooses general relativity's static geometry for itself; and (3) keeps these
properties on a random scatter of events, where the lattice effects of a regular grid are absent and relabelling the
points changes nothing. Counting events as volume also removes the mean vacuum energy and leaves a small cosmological
constant of causal set theory's "everpresent" form. On four-dimensional random events, a fermion attracts once its
regulator carries the curvature term motivated by the Lichnerowicz identity, and the size of Newton's constant is then
set by the heavy regulator modes. The idea is Sakharov's; what is new is the demonstration that it works on a discrete
substrate, with forecasts frozen in the research repository before the runs that tested them.

## Check it yourself (seconds, numpy only)

```
pip install -r requirements.txt
python reproduce/check_static.py
```

This **reconstructs** three published comparisons from the archived run records. It does not rerun any simulation.

1. **Planar defects.** For two equal, static planar mass defects in one periodic box, the forecast (calibrated
   charges contracted with the vacuum's response kernel) matches exact relaxation of the lapse. The worst miss is 0.70%
   in energy and 0.75% in force over separations 4–16, for both cell-rate rules and three held-out strengths. The miss
   shrinks in proportion to the strength.
2. **Two bound knots.** Two rest Skyrme knots coupled to the lapse attract along every tested direction. The pull
   falls as d^−2.007. **The frozen amplitude forecast missed:** the measured pull is about 4.4% below it. The script
   prints that residual for every pair. Beside it, the script shows a correction found *after* the data: the knot
   feels a lapse gradient with a "passive" charge 0.9575 times its "active" charge. Dividing by that factor gives
   0.996–0.999 at separations of 8 or more. The correction is labelled as post hoc wherever it appears.
3. **Dissimilar knots, forecast after that correction.** The force ratio between a squeezed and a stretched knot was
   forecast from single-body charges before the pair runs. It matches to 0.013% (h = 0.2) and 0.017% (h = 0.15). The
   active–passive gap shrinks roughly as h² over h = 0.2 to 0.1.

The script compares its output with `reproduce/expected.json` and with the archived outputs of the original
recomputation scripts, and exits non-zero on any mismatch.

```
python reproduce/check_extension.py
```

This **checks** the numbers behind Sections 4–7 and 9 (versions 3.5 and 3.6) against the archived scored and recomputed outputs of
studies GC124–GC145 in `data/metric/` and `data/tensor/`. It reads those outputs; it does not reconstruct them from raw records, which
stay in the research repository.

## Layout

| Path | What it is |
|---|---|
| `reproduce/check_static.py` | The one-command check above |
| `reproduce/expected.json` | Reference values for the check |
| `data/gc92/` | Planar-defect test: frozen calibration (kernel, charges, forecast) and run records |
| `data/gc95/` | Knot-pair test: frozen calibration and forecasts, per-pair records, passive-charge diagnostic |
| `data/gc96/` | Dissimilar-knot test: single-body records, frozen pair forecast, pair records |
| `data/gc123/` | Absolute-amplitude test at h = 0.12: isolated-knot record, frozen forecast, pair records |
| `data/gc98/` | Light under two counting rules: speed and bending records (Figure 7, Appendix B) |
| `reproduce/check_extension.py` | Checks the Section 4–8 numbers against `data/metric/` and `data/tensor/` |
| `data/metric/` | Scored and recomputed outputs of GC127–GC145: free clock and cell shapes, nonlinear spinor construction, frame and connection, dynamics (Sections 5–6); one Newton constant and real-time waves (GC134, GC135); random substrate in 2D and 4D (GC136–GC141, Section 7); photon contribution to the stiffness (GC142); cosmological constant (GC144, GC145, Section 8) |
| `data/tensor/` | Scored outputs of the tensor-sector studies (Section 4, Figure 5, the GC124 mass scaling and the GC124–126 ghost tests) |
| `docs/reviews/` | The original study notes and external reviews, verbatim, for context |
| `paper/` | LaTeX source (`main.tex`) and `make_figures.py`, which reads committed records only |
| `PROVENANCE.md` | Source commit and SHA-256 of every copied file, and the freeze-before-run commit order |

## Two kinds of check

- **Reconstructs:** rebuilds a published number from archived records, in seconds. That is everything here so far.
- **Reruns:** repeats the simulation. The simulation code will be added per figure, with run times; PC-scale runs
  will be marked.

## Assumptions

The results rest on a short list of stated assumptions: each event counts as one unit of proper four-volume; the
matter sectors used (Dirac–Kähler fermions and Skyrme knots for the static forecasts, lattice spinors with
Pauli–Villars regulator partners for the tensor, metric and dynamics results); local normal ordering on the regular
lattice; a declared coupling that sets Newton's constant in knot units; and Euclidean vacuum calculations with exact
continuation to real frequency. The full list is in the paper's Assumptions section.

## How to cite

Benear, R. (2026). *Induced Gravity from a Counted-Vacuum Model*.
Zenodo. https://doi.org/10.5281/zenodo.24909221

## License

Code and data: MIT (`LICENSE`). Paper and figures: CC BY 4.0 (`paper/LICENSE.md`).
