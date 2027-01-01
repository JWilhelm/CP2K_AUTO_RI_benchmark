# Benchmark of the automatic RI basis sets (AUTO_RI) of RI-RS in CP2K

Hartree-Fock exchange, RPA and GW calculations with the RI basis set that CP2K generates with `AUTO_RI`, for five values of `RI_AO_RATIO`
(number of RI functions per atomic orbital; default 3): 1.5, 2, 2.5, 3 and 4.

- **Before**: CP2K master with the pull requests cp2k/cp2k#7514, cp2k/cp2k#7484 and cp2k/cp2k#7321
- **This pull request**: in addition the new AUTO_RI

**All numbers, figures and run times on this page are from an earlier version of the pull request (30 December 2026), which fits the RI functions with the nearest neighbors for every
`RI_AO_RATIO`.** The present version does so only above 3.1. New calculations with it are running and will replace this page. Exception: the all-electron GW calculations of MgO and ZnO already use newer
versions, see below.

## Errors

![errors of molecules](errors_molecules.png)

![errors of crystals](errors_crystals.png)

First figure: median of the absolute errors of all molecules. Second figure: mean and largest absolute error of all calculations of the panel. Largest absolute error of the second figure with `RI_AO_RATIO 3`, before and
with this pull request: total energy 97 and 25 meV per atom (NiO), RPA correlation energy 17 and 9 meV per atom (without the hBN layer, see below), band gap 240 (3×3 MoS₂ layer) and 5 meV (4×4 MoS₂ layer).

**COHSEX, hBN.** Static COHSEX moves a very high level below the valence band, before and with this pull request, so that the band gap printed by CP2K is negative. The figure and
`results.csv` contain the gap between the levels of the PBE band edges.

| calculations | quantity | RI-RS grid points per orbital | reference |
|---|---|---|---|
| 100 molecules of GW100, GTH pseudopotentials | G₀W₀@PBE HOMO and LUMO, Hartree-Fock energy with PBE orbitals, RPA correlation energy | 30 (`EPS_FILTER 1.0E-12`) and 7 (default of `GRID_OPTIMIZATION`, default `EPS_FILTER`) | this pull request, `RI_AO_RATIO 8`, 30 grid points |
| 15 molecules with all electrons, cc-pVDZ | Hartree-Fock energy | 30 | Hartree-Fock with four-center integrals, without RI |
| crystals of [CP2K_RI_RS_benchmark_set](https://github.com/JWilhelm/CP2K_RI_RS_benchmark_set) | total energy with HSE06, PBE0 or ωB97X-D, RPA correlation energy | as in the benchmark set | this pull request, `RI_AO_RATIO 10` (exceptions below) |
| crystals of the same set | G₀W₀, evGW₀ or static COHSEX band gap, Padé approximation for the analytic continuation | as in the benchmark set | this pull request, `RI_AO_RATIO 8` with k-points, 10 at the Γ-point (exceptions below; MgO and ZnO with all electrons: CP2K master) |

**References with a smaller `RI_AO_RATIO`.** With very many RI functions some calculations stop with an error message: the
RI functions become nearly linearly dependent, or the number of RI-RS grid points of the benchmark set is too small for them. The reference has
`RI_AO_RATIO 8` for `HSE06_Al_metal_aug-TZVP_k12`, `RPA_Al_metal_ccGRB-Q_k8`, `RPA_forces_Li_UKS_metal_QZ-RPA_k8`, `HSE06_Si216_aug-DZVP_Gamma` and `HSE06_MgO_aug-DZVP_k8` (Li and
Si216: not enough memory for 10), and `RI_AO_RATIO 6` for `HSE06_Kr_aug-TZVP_k6`, `COHSEX_hBN_aug-DZVP_Gamma`, `RPA_H2O64_DZVP_Gamma`, `HSE06_Fe_UKS_TZVP_k8`,
`GW_WSe2_aug-TZVP_k12` and the two MoS₂ supercells at the Γ-point. The folder names `reference_ratio_...` contain the value for every calculation.

**Same settings before and with this pull request.** For every calculation, the inputs before and with this pull request are the same except for `RI_AO_RATIO` and defaults that this
pull request changes. Two of them are written explicitly in the inputs: `RI_CUTOFF_ATTENUATION 0.2` for molecules (before: truncated Coulomb metric) and `TIKHONOV 1.0E-6` for GW with
k-points (before: 1.0E-4). The third, `REGULARIZATION_RI` for GW and RPA of molecules with `AUTO_RI`, is now 1.0E-6 (before: 0) and not written in the inputs. No other parameter was adjusted for single materials; for iron, `MAX_SCF` is 1000 instead of 400 with `RI_AO_RATIO` 1.5, 4 and 6 (before and with
this pull request). The k-point meshes, plane-wave cutoffs and basis sets are those of the benchmark set; their convergence is not tested here, because the reference uses the same ones.

**How the defaults were chosen.** ω = 0.2 bohr⁻¹ keeps the RI metric short-ranged (1/r is reduced to below 1 % beyond 5 Å). `TIKHONOV`: the band gaps of 17 crystals agree within 1-2 meV for 10⁻⁶ and
10⁻⁸. The numerical parameters of the fit (number of improvement steps, ratio of the exponents) were chosen during the development with GW100 molecules and some of these crystals; both sets
are therefore not independent tests. For molecules, the code before this pull request does not accept the metric erfc(ωr)/r, so that the contributions of the new fit and of the new
metric are not separated. For crystals, the metric is the same before and with this pull request.

**Uncertainty of the reference.** The 100 molecules were also calculated with the AUTO_RI before this pull request and `RI_AO_RATIO 8`. Both references differ by 3 meV
for the HOMO, 1 meV for the LUMO, 1 meV per atom for the Hartree-Fock energy and 2 meV per atom for the RPA correlation energy (median of the absolute differences; largest
difference of the HOMO: 26 meV for C₂H₃I). Errors of a few meV are therefore comparable to the uncertainty of the reference.
Against the reference from before this pull request, the median errors with the default grid and `RI_AO_RATIO 3` are, before and with this pull request: HOMO 7 and 4 meV, LUMO 4 and
3 meV, Hartree-Fock energy 4.3 and 4.5 meV per atom, RPA correlation energy 3.4 and 1.2 meV per atom.

**Default RI-RS grid (7 points per orbital).** The Hartree-Fock energy with this grid does not become better on average: 7.9 meV per atom before and 8.6 with this pull request (mean,
`RI_AO_RATIO 3`), and the error becomes larger for 55 of the 100 molecules (with 30 points for 13), the most for molecules with Cl and Br (Cl₂ 7 → 65, Br₂ 1 → 32, CBr₄ 18 → 44 meV per atom). With 30 points per orbital the median
decreases from 2.1 to 0.5 meV per atom: `RS_AO_RATIO` has to be increased for accurate total energies. The HOMO of O₃ is wrong by 0.7 eV with the default grid, before and with this pull request.

**Iron (HSE06, ferromagnetic).** The convergence of the SCF depends strongly on the mixing. Three settings (`ALPHA`/`NBROYDEN` 0.05/20, 0.1/20 and 0.2/8) were tested with `RI_AO_RATIO` 2, 2.5
and 3 and at most 400 steps: before, 5 of 9 calculations converged, with this pull request 6 of 9. The errors below are those of 0.1/20, the only setting with which all of these
calculations converged. Because the RI functions are fitted a second time after the fourth SCF step, the converged energy with this pull request depends on the mixing: by up to
1.5 meV per atom with `RI_AO_RATIO 3` and 3 meV with 2 (before: below 0.01 meV).

The panels contain only the materials for which the calculations with all five values and the reference are finished. Every material and molecule of the error benchmark is listed in `results.csv`; calculations of the benchmark set for
which only the run time was measured (forces, bands, further k-point meshes, molecular dynamics, real-time BSE) are only in `run_times.csv`.
A calculation that ran out of memory or did not converge is marked `not finished`. 

**Not in the panels:**

- `RPA_forces_hBN_ccGRB-Q_k12`: the RPA correlation energy changes by 0.3 eV per atom between `RI_AO_RATIO` 4 and 10, so that the error is 250 to 330 meV per atom in every
  completed calculation, before and with this pull request. The cause is not known yet. Before this pull request, the calculation with `RI_AO_RATIO 4` stops with an error message.
- `HSE06_Fe_UKS_TZVP_k8`: the SCF before this pull request does not converge with `RI_AO_RATIO 1.5`. Errors with 2, 2.5, 3 and 4: before 6.7, 0.8, 0.7 and 1.9 meV per atom, with
  this pull request 16.8, 3.1, 2.3 and 2.2 meV per atom.
- Aluminum with GW (four k-point meshes): a metal, without a band gap; only the run time is compared.
- `HSE06_GaAs_aug-TZVP_k8`: the calculations with `RI_AO_RATIO` 6 and 10 were not finished when this page was written, so that there is no reference yet (`not finished` in `results.csv`).

**All-electron GW of MgO and ZnO: corrected on 1 January 2027.** The gaps published here earlier were wrong for both versions of CP2K, because the correction
cp2k/cp2k#7542 was missing: all-electron band energies were wrong at k-points that are not on the k-point mesh of the SCF. The reference gap changes from 6.21 to 7.66 eV (MgO) and from
2.07 to 3.18 eV (ZnO). The new inputs and outputs are in `crystals_GW_MgO_ZnO.tar.gz`; the folders `GW_MgO_all-electron_def2-TZVP_k4`, `GW_ZnO_all-electron_def2-TZVP_k4` and
`crystals_GW_MgO_more_grid_points` in `crystals.tar.gz` are outdated. For these two crystals:

- "Before" and the reference (`RI_AO_RATIO 8`) are the CP2K master e6a3514, with the pull request 7321, but without 7514 and 7484. An earlier version of this pull request gives the same gaps within 1 meV with `RI_AO_RATIO 8`.
- "This pull request" is commit b7d8840 with `RI_AO_RATIO` 2.5 and 4, and a working version shortly before this commit with 1.5, 2 and 3.

**MoS₂ supercells.** With this pull request, the band gap error of the 3×3 supercell is 3 meV with `RI_AO_RATIO 3`, but 74 meV with 4 (4×4: 5 and 21 meV). The small errors with 3 are therefore
partly accidental; the reference of both has only `RI_AO_RATIO 6`.

**Materials and molecules that become clearly worse with this pull request** (absolute errors before → with this pull request; all others in `results.csv`):

- `RI_AO_RATIO 3`, crystals: band gap of ZrO₂ 0 → 4 meV; RPA correlation energy of polyacetylene 4.3 → 8.7 and hBN 253 → 299 meV per atom;
  HSE06 energy of iron 0.7 → 2.3 meV per atom. The median error of the 19 band gaps is 2 meV before and with this pull request, the mean decreases from 20 to 2 meV, mostly because of MoS₂ supercells.
- `RI_AO_RATIO 3`, molecules, default grid: HOMO of BF 6 → 37, K₂ 17 → 42, KH 13 → 35, Ag₂ 6 → 25 and CI₄ 2 → 19 meV; Hartree-Fock energies see above. With 30 grid points per orbital: LUMO of
  BeO 6 → 22 meV. All-electron LUMO of GaCl 22 → 61 meV.
- `RI_AO_RATIO 2`, medians and means of the calculations in the figures: total energy 0.8 → 1.2 meV per atom (median), band gap 3 → 6 meV (median), RPA correlation energy 4.8 → 5.9 meV per atom (mean).
- `RI_AO_RATIO 2`, crystals: band gap of the 4×4 MoS₂ supercell 43 → 67 meV; RPA correlation energy of 64 H₂O 7 → 16, aluminum 4.5 → 9.0 and polyacetylene 2.9 → 9.2 meV per atom;
  HSE06 energy of iron 6.7 → 16.8 and NaCl 0.8 → 2.4 meV per atom.
- `RI_AO_RATIO 2`, molecules: LUMO of Na₄ 49 → 159, Na₆ 14 → 116, Na₂ 14 → 88 and MgO 15 → 88 meV; all-electron LUMO of GaCl 14 → 592 and GaH₃ 32 → 424 meV. Use
  `RI_AO_RATIO 3` or larger for empty orbitals.

## Run times

![run times](run_times.png)

Wall time of the calculations of the RI-RS benchmark set. The calculation before and the one with this pull request ran on the same node at the same time, with
32 cores each (two AMD EPYC 7763, 128 cores per node). All values, also for the other `RI_AO_RATIO`, are in `run_times.csv` (1.5, 2, 2.5 and 3). The default of `TIKHONOV` for GW with
k-points was still 10⁻⁴ in these calculations; the number of operations does not depend on it.

Of 87 calculations, 27 take more than 1.2 times as long with `RI_AO_RATIO 2.5` as before with 3. With `RI_AO_RATIO 3`, a calculation takes 1.2 times as long (median), the
sum of all wall times increases by 34 %, and 8 calculations take more than twice as long. The largest factors are those of the HSE06 forces of silicon (403 → 1986 s, 1872 s with 2.5) and of an hBN
layer (219 → 602 s). For silicon, `D_LP_COMPUTATION AUTO`
chooses the numerical integration with this pull request and the analytic integrals before, because its estimate counts only the integrals, not the forces. With `D_LP_COMPUTATION ANALYTIC`, the
calculation takes 602 s with this pull request (`run_times_forces_Si_analytic`; other calculations ran on this node). The same choice was made before this pull request with `RI_AO_RATIO` 1.5 and 2.

**Memory.** The memory of a calculation on 32 cores is practically the same with `RI_AO_RATIO 3` (median of the ratios 1.00). It increases most for the RPA of aluminum
(`RPA_Al_metal_ccGRB-Q_k8`, 16 → 25 GB) and the HSE06 band structure of silicon (7.8 → 9.5 GB) and decreases most for GW of ZrO₂ (55 → 16 GB).

## Further changes for users

- The fit is weighted with the density matrix of the SCF (GW, RPA) or of the current SCF step (Hartree-Fock). For Hartree-Fock, the first fit uses the density matrix of `SCF_GUESS`; it is
  repeated only for the first geometry, if the density matrix of an atom changes by more than `MAX_CHANGE_DENSITY_MATRIX` (in the version of this page: once, after four SCF steps).
- `AUTO_RI` generates its starting functions itself; the size given with `AUTO_BASIS RI_AUX` has no influence. A given `BASIS_SET RI_AUX` is still used as the starting set.
- `RESTART_FILE_NAME` (RPA and Hartree-Fock with k-points): files of older versions are rejected; the basis sets, `RI_AO_RATIO` and `RI_CUTOFF_ATTENUATION` have to be those of the file.
  `Z_lP.matrix` (GW of molecules and at the Γ-point): files of older versions or with another RI metric are rejected.
- Removed keywords: `OCC_EMPTY_FRONTIER_ORBITAL_WINDOW`, `REBUILD_INTERVAL` and `REBUILD_EPS_SCF_FACTOR` of `AUTO_RI`; `CUTOFF_RADIUS_RI` of `RI_RS` (Hartree-Fock) and `RI_RS_RPA`.
- `CUTOFF_RADIUS_RI` still exists in the `GW` section for GW without RI-RS.
- `GRID_OPTIMIZATION` leaves out combinations of RI functions that contribute less than 10⁻¹⁰ of the sum of the squared three-center integrals, also without `AUTO_RI`.
- Regtests: the finite-difference tests of the H₂ slab check the three force components of one atom instead of both.

## Files

- `results.csv`: errors of all test cases, in meV or meV per atom; also exact exchange with RPA and the orbital energies of the all-electron molecules
- `*.tar.gz`: inputs and outputs, one folder per calculation and `RI_AO_RATIO`. Lines with user, host and folder names are removed from the outputs.
- `scripts`: plots of the figures (`plot_errors.py`: molecules)
