# Spin-orbit coupling in an energy window (`SOC_WINDOW_OCC`, `SOC_WINDOW_VIRT`) in CP2K

Inputs, outputs and scripts for a CP2K pull request that corrects the energy windows of `PROPERTIES%BANDSTRUCTURE%SOC`: spin-orbit coupling (SOC) only for occupied states down to `SOC_WINDOW_OCC` below the valence band maximum (VBM) and for empty states up to `SOC_WINDOW_VIRT` above the conduction band minimum (CBM).

![WSe₂](WSe2.png)

Monolayer WSe₂, periodic in x and y, 6×6 k-point mesh, PBE, aug-TZVP-MOLOPT-GTH tier 2, GTH-PBE pseudopotentials with SOC. Levels at the K point.

| Folder | `SOC_WINDOW_OCC` (eV) | `SOC_WINDOW_VIRT` (eV) |
|---|---|---|
| `WSe2_none` | off | off |
| `WSe2_occ` | 5 | off |
| `WSe2_virt` | off | 5 |
| `WSe2_both` | 5 | 5 |
| `WSe2_occ01` | 0.1 (`SOC_WINDOW_SMEARING` 0.05) | 50 |

- `before`: the current CP2K master of 31 December 2026 (commit 078098e758). `pr`: with the pull request.
- In each folder: `input.inp`, `run.out.gz` and all levels at all k-points (`bandstructure_SCF_and_G0W0_plus_SOC.gz`).
- `plot.py` draws the figure and prints the numbers. `pull_request.diff`: the change.

The cut-off of the window is smooth (`SOC_WINDOW_SMEARING`, default 1 eV). A window that is not much larger than this width also reduces SOC at the band edges, as `WSe2_occ01` shows (band gap 1.28 eV instead of 1.25 eV): choose the windows several times larger than the width. User names, computer names and folder names were removed from the outputs.
