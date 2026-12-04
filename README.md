# FPM Algorithmic Lending & Empirical Credit Governance

Research code and manuscript build scripts for doctoral work at ISBR Business School, Bengaluru.
All empirical pipelines are configured to run deterministically without synthetic data generation.

## Repository Layout
- `src/` — Data loading, econometric/mechanism pipelines, sensitivity scripts, and PDF build scripts.
  - `module1_pipeline.py` — Origination mechanism pipeline (`M0`–`M2`) on relational Home Credit data (`N = 307,511`).
  - `dpdp_sensitivity_analysis.py` — Analytical Equalized Odds partial-identification bounds across flip rates `eta`.
  - `generate_essay1_extras.py` & `build_essay1_pdf.py` — Subgroup summary tables and Essay 1 PDF compilation.
  - `module2_fannie_mae_pipeline.py` & `build_essay2_pdf.py` — Longitudinal servicing pipeline (`M0`, `M3a`, `M3b`, `M4`) and Essay 2 PDF compilation (`N = 485,910`).
- `manuscripts/` — LaTeX (`.tex`) and compiled PDF working papers for individual essays.
- `outputs/` — Generated CSV result tables and figures (keep raw/large datasets out of Git via `.gitignore`).

## Setup & Execution (`iisc-gpu` Conda Environment)
1. Activate `conda activate iisc-gpu` and change directory to `C:\Users\iamna\FPM_Algorithmic_Lending`.
2. Run `python src\module1_pipeline.py` and `python src\dpdp_sensitivity_analysis.py`.

## Notes on Reproducibility & Data Privacy
- Raw and processed datasets (`data/`, large `.csv`/`.xlsx` files, and local artifacts) should be excluded in `.gitignore` so sensitive or large files are not committed unintentionally.
- Always inspect script headers and inline comments before running econometric or fairness routines to verify input file paths and parameter settings.
