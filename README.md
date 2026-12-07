# Global Open-Ocean Tropical Cyclone Genesis Model — Locked Specification & Blind Evaluation Artifacts

Locked model specification, standardized regression weights, single-shot 2021–2025 blind test outputs, and accompanying write-ups for a physics-invariant, 17-predictor global open-ocean tropical cyclone genesis model.

> **Repository Scope:** This is an artifact and model-card release containing the locked specification, final weights, evaluation outputs, and documentation. Raw ERA5/IBTrACS preprocessing, training, and plotting scripts are not included in this repository.

## Repository Contents

| File | Description |
| :--- | :--- |
| `final_spec.md` | Complete predictor definitions, open-ocean isolation rules, hemisphere sign conventions, and evaluation design. |
| `locked_spec.json` | Pre-registered model lock file containing feature names, standardization parameters (means and standard deviations), logistic/ridge regression weights, universal and per-basin intercepts, and operating thresholds locked prior to reading 2021–2025 test data. |
| `test_global_results.csv` | Single-shot 2021–2025 evaluation metrics split into Primary (strictly blind) and Secondary (semi-blind) basin blocks. |
| `manuscript.md` | Full scientific manuscript detailing methods, physical predictors, blind-test findings, and limitations. |
| `article_plain_language.md` | Accessible summary of the study and findings for general readers. |

## Core Scientific Findings

All model choices, weights (fitted on 2005–2015), and operating thresholds (locked on 2016–2020) were frozen before downloading and evaluating 2021–2025 data for three untouched basins (West Pacific, South Indian, and South Pacific):

* **Universal pre-genesis physics:** Replacing raw sea-surface temperature with relative SST and dropping box-mean MSLP (retaining the ring-minus-core pressure deficit) enables a single **universal-intercept** logistic model to outperform per-basin recalibration on unseen basins (Brier Skill Score **0.56** vs. **0.51**; calibration bias **−0.01** vs. **−0.06**).
* **Sharp 48-hour predictability horizon:** At 48 hours, the locked model achieves **0.94 ROC-AUC** across the three blind basins versus **0.82** for location and season alone (gain 95% CI: `[+0.07, +0.18]`). At the pre-locked `0.442` threshold, it detects **78%** of developing cyclones with an **11%** false alarm rate. At 72 hours (`0.84` AUC), the margin over location and season is not statistically established (`[−0.02, +0.14]`).
* **Pre-registered null result on intensity:** Pre-genesis synoptic boxes show no reliable skill for eventual major-cyclone status (Cat 3+ AUC **0.58** at 48 h; **0.51** at 72 h, below location + season) or lifetime peak wind (**33.5 kt** error vs. **33.1 kt** basin climatology; $R^2 = -0.06$). Short-range formation is readable in the pre-genesis environment; eventual severity is not.

**Largest 48-hour genesis predictors:** Inner 850-hPa cyclonic vorticity, relative SST, deep vertical wind shear (negative), inner 500-hPa vorticity, and low-level humidity.

## Locked 2021–2025 Evaluation Results

| Block & Basin | 48h Genesis AUC | 48h BSS | 72h Genesis AUC | 48h Cat 3+ AUC | 48h Peak Wind $R^2$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Primary (Strictly Blind)** | | | | | |
| West Pacific | 0.95 [0.89, 0.99] | 0.62 | 0.79 [0.66, 0.90] | 0.59 [0.41, 0.78] | −0.05 |
| South Indian | 0.92 [0.87, 0.97] | 0.45 | 0.88 [0.79, 0.94] | 0.43 [0.27, 0.60] | −0.13 |
| South Pacific | 0.97 [0.90, 1.00] | 0.55 | 0.83 [0.64, 0.97] | *n* = 2 majors | 0.23 (*n* = 7) |
| **Pooled Blind (3 basins)** | **0.94 [0.91, 0.96]** | **0.51** *(0.56 univ.)* | **0.84 [0.78, 0.90]** | **0.58 [0.45, 0.70]** | **−0.06 [−0.17, 0.05]** |
| **Secondary (Semi-Blind)** | | | | | |
| North Atlantic | 0.87 [0.76, 0.96] | — | 0.69 [0.45, 0.92] | 0.46 | — |
| East Pacific | 0.92 [0.86, 0.97] | — | 0.90 [0.83, 0.96] | 0.56 | — |
| **All 5 Basins Pooled** | **0.93 [0.90, 0.95]** | — | **0.84 [0.80, 0.89]** | **0.58 [0.49, 0.67]** | — |

*Note: North Atlantic and East Pacific 2021–2025 data were previously evaluated during two-basin development and are therefore separated from the strictly blind three-basin primary test. The 10° open-ocean isolation filter was independently verified using great-circle (haversine) distance across ±180° with zero dateline violations.*

## Applying the Locked Weights

Because the locked genesis model is a standard unweighted regularized logistic regression, inference can be implemented directly from `locked_spec.json` and the predictor formulas in `final_spec.md`:

$$z = \beta_0 + \sum_{i=1}^{17} \beta_i \left(\frac{x_i - \mu_i}{\sigma_i}\right), \qquad P(\text{genesis}) = \frac{1}{1 + e^{-z}}$$

* **Locked thresholds (2016–2020 validation):** `0.442` (48 h genesis), `0.336` (72 h genesis), `0.345` (48 h Cat 3+), `0.484` (72 h Cat 3+).
* **Recommended intercept:** Use the **universal intercept** ($\beta_0$) for unseen basins or global application, as it outperformed per-basin intercepts on the blind test.

## Data Attribution & License

* **Source datasets referenced by the study:** ERA5 hourly atmospheric reanalysis (Copernicus Climate Change Service / ECMWF) and IBTrACS tropical cyclone best-track archive (NOAA NCEI).
* **License:** *[Choose CC-BY-4.0 for documentation/artifacts or MIT if you want permissive code reuse of the JSON weights, and add a matching `LICENSE` file.]*

## Disclaimer

These artifacts are published for scientific research and reproducibility only. They do not constitute an operational forecasting system; always consult official meteorological agencies (NHC, JTWC, JMA, BoM, MetService, Météo-France) for active tropical cyclone advisories and warnings.
