# HLTH-20032: Lean 4 Mathematical Model Formalization for HLTH-20032: HLTH-20032: Formal Global-Health Theory for the Global Burden of Women's Cancers (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20032-womens-cancer-global-health-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20032-womens-cancer-global-health-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25473225.svg)](https://doi.org/10.5281/zenodo.25473225)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20032** (Ophira Ginsburg, Freddie Bray, Michel P. Coleman, et al., *"The global burden of women's cancers: a grand challenge in global health"*, *The Lancet*, 2017; published online 2016, `doi:10.1016/S0140-6736(16)31392-7`).

## Main Formalized Theorems (`WomensCancerGlobalHealthResolution.lean`)
1. `mir_stage_shift_identity`: Exact mortality-to-incidence ratio $\mathrm{MIR}(\alpha) = 1 - s_L - \alpha(s_E - s_L)$ and strict lives-saved gain $I(\alpha_2 - \alpha_1)(s_E - s_L) > 0$ from early-stage shift.
2. `kitagawa_global_survival_gap_decomposition` & `early_detection_treatment_supermodularity`: Exact 4-term HIC–LMIC survival-gap decomposition and strict supermodularity of joint early detection and treatment strengthening.
3. `prevention_screening_cascade_dominance`: Exact combined mortality reduction from primary prevention plus early-detection screening, strictly dominating either standalone arm.
4. `budget_marginal_lives_saved_optimality` & `global_mir_convex_hull_bound`: Strict marginal lives-saved budget reallocation dominance and `finSum` global MIR convex-hull bounds.
5. `womens_cancer_lmic_hic_witness`: Concrete verified `RatQ` LMIC–HIC supermodularity witness.

## Verification
```bash
lean -o WomensCancerGlobalHealthResolution.olean WomensCancerGlobalHealthResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25473225`](https://doi.org/10.5281/zenodo.25473225)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25473224`](https://doi.org/10.5281/zenodo.25473224)

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
