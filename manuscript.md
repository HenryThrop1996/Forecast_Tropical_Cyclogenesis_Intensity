# Tropical cyclogenesis is predictable two days ahead from reanalysis precursors in every major open-ocean basin; eventual intensity is not

## Abstract

We ask whether the formation of tropical cyclones, and how intense they become, can be predicted 48–72 h before a system first reaches 34 kt
using only ERA5 reanalysis fields around its precursor disturbance. From IBTrACS best tracks with uniform 1-minute winds (2005–2025) we build an
open-ocean catalogue of 378 cyclones that became major hurricanes (Cat 3+), 620 that did not, and 2375 non-developing
disturbances in five basins, and fit one regularised logistic model with 17 ocean-only predictors on 2005–2015. The specification was locked
before any 2021–2025 data from the West Pacific, South Indian or South Pacific were read. On that blind test the model separates developing from
non-developing disturbances 48 h ahead with ROC-AUC 0.94 [0.91, 0.96] and Brier skill score 0.51 [0.40, 0.62], against an AUC of 0.82
for location and season alone; at 72 h the AUC is 0.84 [0.78, 0.90]. The same weights work in both hemispheres. In contrast, the pre-registered tests of
intensity are null: Cat 3+ given genesis has AUC 0.58 [0.45, 0.70] and lifetime peak wind has R² −0.06 [−0.17, 0.05]. Whether a disturbance develops is
written in the disturbance two days earlier; how strong it becomes is not.

## 1. Introduction

Genesis guidance and intensity guidance are usually treated as separate problems. We test both with one design and one question: what does the
large-scale state around a precursor, as analysed at 0.25°, say 48–72 h before genesis? Three design choices matter for the answer. Negatives are real,
tracked disturbances that failed to develop, not random points. Every model is judged against a baseline that knows only location and season. And the
final specification was fixed before the test data were touched, including the parts expected to fail.

## 2. Data and methods

**Cyclones.** IBTrACS v04r01, US-agency 1-minute winds in all basins. t₀ is the first best-track fix ≥ 34 kt; the event is kept if it is tropical,
5–20° from the equator and ≥ 300 km from land (IBTrACS distance, Natural Earth coastline and ERA5 land mask). Cat 3+ means ≥ 96 kt at any later
tropical fix. **Non-developers.** 12-hourly ERA5 850-hPa cyclonic vorticity (relative vorticity × sign of latitude), averaged over a 2.5° disc, is
tracked; a disturbance qualifies if it exceeds a threshold set from training-year precursors, lasts ≥ 48 h over SST > 26 °C in the same domain, and
stays ≥ 10° (great-circle) from every best-track system from 72 h before to 96 h after. **Precursor box.** For every event the same tracker gives the
vortex position 48 h and 72 h earlier; events whose precursor centre is over land or within 300 km of it are excluded. **Predictors.** 17 ocean-only
means in a 15° box on the precursor: relative SST, humidity, lapse rate, 200-hPa temperature, ring-minus-core pressure deficit, 850- and 500-hPa
vorticity, divergence, shear, zonal winds and 10-m wind speed (final_spec.md). **Models.** L2 logistic regression for genesis and Cat 3+ given genesis,
ridge regression for lifetime peak wind; unweighted; one set of weights plus a per-basin intercept fitted on 2005–2015; thresholds from 2016–2020.
**Evaluation.** ROC-AUC and Brier skill score against each basin's training-year base rate, with stratified bootstrap 95% intervals. Primary block:
West Pacific, South Indian and South Pacific 2021–2025, never read before the lock. Secondary block: North Atlantic and East Pacific 2021–2025,
which an earlier two-basin model had already been tested on once.

## 3. Results

**3.1 Development path (2005–2020).** A two-basin model applied unchanged to three unseen basins ranked events well (AUC 0.86,
0.93, 0.94) but over-predicted (bias +0.15 to +0.21). Screening every predictor for
basin-dependent slopes found one sign reversal: box-mean sea-level pressure, positive in the East Pacific (+0.80) and negative in the other
four basins (−1.27 to −0.69). Dropping it and replacing raw with relative SST raised mean leave-one-basin-out AUC from
0.905 to 0.914; basin weighting and boosted trees added nothing.

**3.2 Blind test of genesis (2021–2025).**

| Basin | Lead (h) | Positives / negatives | AUC | Location + season AUC | BSS (basin intercepts) | BSS (universal) | Bias: basin / universal | Hits / false alarms |
|---|---|---|---|---|---|---|---|---|
| West Pacific | 48 | 39 / 28 | 0.95 [0.89, 0.99] | 0.76 | 0.62 [0.45, 0.76] | 0.61 | −0.03 / −0.04 | 95% / 29% |
| West Pacific | 72 | 32 / 24 | 0.79 [0.66, 0.90] | 0.71 | 0.29 [0.06, 0.51] | 0.30 | +0.05 / +0.03 | 97% / 62% |
| South Indian | 48 | 49 / 79 | 0.92 [0.87, 0.97] | 0.85 | 0.45 [0.28, 0.60] | 0.53 | −0.09 / −0.02 | 67% / 8% |
| South Indian | 72 | 40 / 48 | 0.88 [0.79, 0.94] | 0.84 | 0.37 [0.20, 0.52] | 0.46 | −0.12 / −0.03 | 78% / 19% |
| South Pacific | 48 | 7 / 35 | 0.97 [0.90, 1.00] | 0.73 | 0.55 [0.30, 0.77] | 0.58 | −0.04 / +0.03 | 57% / 3% |
| South Pacific | 72 | 11 / 20 | 0.83 [0.64, 0.97] | 0.80 | 0.35 [0.01, 0.64] | 0.35 | −0.10 / −0.01 | 64% / 10% |
| **WP + SI + SP (blind)** | 48 | 95 / 142 | 0.94 [0.91, 0.96] | 0.82 | 0.51 [0.40, 0.62] | 0.56 | −0.06 / −0.01 | 78% / 11% |
| **WP + SI + SP (blind)** | 72 | 83 / 92 | 0.84 [0.78, 0.90] | 0.78 | 0.34 [0.21, 0.46] | 0.39 | −0.06 / −0.01 | 83% / 28% |
| North Atlantic | 48 | 27 / 20 | 0.87 [0.76, 0.96] | 0.55 | 0.47 [0.25, 0.65] | 0.29 | −0.05 / −0.19 | 85% / 35% |
| North Atlantic | 72 | 24 / 11 | 0.69 [0.45, 0.92] | 0.62 | 0.15 [−0.23, 0.48] | −0.06 | −0.13 / −0.24 | 83% / 45% |
| East Pacific | 48 | 60 / 59 | 0.92 [0.86, 0.97] | 0.90 | 0.57 [0.42, 0.69] | 0.52 | +0.00 / −0.09 | 88% / 19% |
| East Pacific | 72 | 42 / 43 | 0.90 [0.83, 0.96] | 0.89 | 0.50 [0.34, 0.64] | 0.48 | +0.03 / −0.06 | 95% / 35% |
| All five (semi-blind) | 48 | 182 / 221 | 0.93 [0.90, 0.95] | 0.82 | 0.52 [0.45, 0.60] | 0.51 | −0.04 / −0.06 | 82% / 15% |
| All five (semi-blind) | 72 | 149 / 146 | 0.84 [0.80, 0.89] | 0.80 | 0.36 [0.26, 0.46] | 0.36 | −0.04 / −0.05 | 87% / 32% |

Pooled over the three blind basins the 48-h model reaches AUC 0.94 [0.91, 0.96], a gain over location and season of
[+0.07, +0.18], and at the locked threshold detects 78% of cyclones with 11% false alarms.
At 72 h the AUC is 0.84 [0.78, 0.90] and the gain over location and season, [−0.02, +0.14], is not established. Per-basin
intercepts fitted on training years did not improve calibration in the blind basins (Brier skill 0.51 with intercepts, 0.56
without); they helped in the North Atlantic and East Pacific.

**3.3 Blind test of intensity.**

| Basin | Lead (h) | Positives / negatives | AUC | Location + season AUC | BSS (basin intercepts) | BSS (universal) | Bias: basin / universal | Hits / false alarms |
|---|---|---|---|---|---|---|---|---|
| West Pacific | 48 | 20 / 19 | 0.59 [0.41, 0.78] | 0.52 | −0.01 [−0.10, 0.07] | 0.07 | +0.15 / +0.00 | 100% / 100% |
| West Pacific | 72 | 13 / 19 | 0.59 [0.38, 0.79] | 0.52 | −0.07 [−0.21, 0.07] | 0.08 | +0.22 / +0.10 | 92% / 95% |
| South Indian | 48 | 18 / 31 | 0.43 [0.27, 0.60] | 0.59 | −0.11 [−0.27, 0.04] | −0.11 | −0.00 / −0.00 | 33% / 55% |
| South Indian | 72 | 16 / 24 | 0.48 [0.29, 0.67] | 0.65 | −0.07 [−0.24, 0.11] | −0.07 | −0.04 / −0.03 | 25% / 12% |
| South Pacific | 48 | 2 / 5 | too few events | | | | | |
| South Pacific | 72 | 3 / 8 | too few events | | | | | |
| **WP + SI + SP (blind)** | 48 | 40 / 55 | 0.58 [0.45, 0.70] | 0.62 | −0.04 [−0.12, 0.05] | 0.00 | +0.07 / +0.00 | 70% / 75% |
| **WP + SI + SP (blind)** | 72 | 32 / 51 | 0.51 [0.38, 0.64] | 0.57 | −0.06 [−0.16, 0.04] | 0.04 | +0.11 / +0.05 | 59% / 55% |
| North Atlantic | 48 | 9 / 18 | 0.46 [0.22, 0.70] | 0.45 | −0.02 [−0.10, 0.07] | −0.05 | −0.02 / +0.08 | 22% / 33% |
| North Atlantic | 72 | 8 / 16 | 0.46 [0.22, 0.70] | 0.47 | −0.08 [−0.21, 0.06] | −0.13 | −0.02 / +0.10 | 0% / 6% |
| East Pacific | 48 | 16 / 44 | 0.56 [0.40, 0.72] | 0.65 | 0.00 [−0.09, 0.10] | −0.12 | +0.05 / +0.16 | 38% / 30% |
| East Pacific | 72 | 11 / 31 | 0.53 [0.33, 0.74] | 0.63 | −0.00 [−0.12, 0.12] | −0.07 | −0.00 / +0.11 | 9% / 0% |
| All five (semi-blind) | 48 | 65 / 117 | 0.58 [0.49, 0.67] | 0.62 | −0.02 [−0.08, 0.03] | −0.04 | +0.05 / +0.07 | 55% / 51% |
| All five (semi-blind) | 72 | 51 / 98 | 0.53 [0.43, 0.63] | 0.60 | −0.05 [−0.12, 0.02] | −0.01 | +0.06 / +0.07 | 39% / 30% |

| Basin | Lead (h) | Cyclones | R² (basin intercepts) | R² (universal) | R² (location + season) | MAE / MAE of reference (kt) | Rank correlation |
|---|---|---|---|---|---|---|---|
| West Pacific | 48 | 39 | −0.05 [−0.18, 0.08] | −0.01 | −0.05 | 34.3 / 34.9 | 0.03 [−0.28, 0.35] |
| West Pacific | 72 | 32 | 0.01 [−0.17, 0.17] | 0.12 | −0.14 | 34.3 / 34.7 | 0.39 [−0.01, 0.69] |
| South Indian | 48 | 49 | −0.13 [−0.38, 0.06] | −0.13 | −0.01 | 32.1 / 30.0 | 0.04 [−0.23, 0.33] |
| South Indian | 72 | 40 | −0.16 [−0.44, 0.10] | −0.15 | 0.03 | 32.2 / 31.0 | −0.04 [−0.35, 0.30] |
| South Pacific | 48 | 7 | 0.23 [0.04, 0.40] | 0.34 | 0.25 | 38.9 / 44.9 | 0.32 [−0.74, 0.97] |
| South Pacific | 72 | 11 | 0.02 [−0.19, 0.27] | 0.29 | −0.18 | 38.5 / 39.2 | −0.24 [−0.80, 0.41] |
| **WP + SI + SP (blind)** | 48 | 95 | −0.06 [−0.17, 0.05] | −0.03 | −0.00 | 33.5 / 33.1 | 0.22 [0.02, 0.39] |
| **WP + SI + SP (blind)** | 72 | 83 | −0.06 [−0.21, 0.08] | 0.03 | −0.07 | 33.9 / 33.5 | 0.15 [−0.07, 0.36] |
| North Atlantic | 48 | 27 | −0.01 [−0.21, 0.14] | −0.02 | −0.02 | 34.7 / 33.7 | −0.05 [−0.48, 0.37] |
| North Atlantic | 72 | 24 | −0.10 [−0.40, 0.08] | −0.10 | −0.09 | 37.3 / 34.6 | −0.26 [−0.59, 0.16] |
| East Pacific | 48 | 60 | 0.06 [−0.09, 0.20] | −0.11 | −0.04 | 27.3 / 27.8 | 0.26 [0.03, 0.49] |
| East Pacific | 72 | 42 | 0.03 [−0.14, 0.19] | −0.08 | 0.01 | 29.6 / 28.7 | 0.15 [−0.18, 0.44] |
| All five (semi-blind) | 48 | 182 | −0.02 [−0.10, 0.06] | −0.05 | −0.01 | 31.6 / 31.4 | 0.25 [0.11, 0.39] |
| All five (semi-blind) | 72 | 149 | −0.05 [−0.16, 0.05] | −0.02 | −0.06 | 33.2 / 32.3 | 0.15 [−0.00, 0.31] |

Neither intensity target is predicted. For Cat 3+ the blind pooled AUC is 0.58 [0.45, 0.70] at 48 h and 0.51 [0.38, 0.64] at 72 h, below location and
season (0.62, 0.57); with 40 major and 55 weaker cyclones the test could detect AUC ≥
0.67. For lifetime peak wind R² is −0.06 [−0.17, 0.05] and the mean error (33.5 kt) equals that of the basin mean
(33.1 kt). The five-basin secondary block agrees (Cat 3+ AUC 0.58 [0.49, 0.67], peak-wind R² −0.02 [−0.10, 0.06]).

**3.4 What the genesis model uses.** The largest standardised weights at 48 h are on inner 850-hPa vorticity, relative SST, deep shear
(negative), inner 500-hPa vorticity and low-level humidity (final_spec.md). In the two-basin analysis, shuffling SST, mid-level humidity or the
inner vorticity at 850 or 500 hPa each cost test skill; no predictor did so for intensity.

## 4. Discussion

*What is new.* (i) A single linear model of the precursor environment, fitted in 2005–2015, predicts genesis 48 h ahead with AUC ≈ 0.94 in three
basins and two hemispheres it was locked against blind. (ii) The signal is carried by the disturbance (a deep, moist, weakly sheared vortex over
relatively warm water), and it transfers between basins once absolute pressure and absolute SST are replaced by local contrasts. (iii) Box-mean
pressure relates to genesis with opposite sign in the East Pacific, which makes pooled models with absolute pressure basin-specific without
appearing so. (iv) A pre-registered null: the same information says nothing useful about whether the cyclone reaches Cat 3 or its peak wind, in any
basin. Majors reach Cat 3 a median 48–83 h after t₀ and peak 7–24° downstream, so the decisive environment is not in the pre-genesis box.

*Limits.* Results are conditional on a trackable open-ocean precursor (45–90% of cyclones at 48 h depending on basin, fewer at 72 h). Predictors are box means,
not fields. Five test seasons give 40 blind majors. The North Atlantic and East Pacific test years are semi-blind. Basin intercepts and
thresholds need recalibration before operational use.

## 5. Data and code

IBTrACS v04r01; ARCO-ERA5 (`gs://gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3`); Natural Earth 1:10m. Code in `src/`
(`run_all.sh`, `run_global_test.sh`); locked specification `outputs/global/locked_spec.json`; all tables in `outputs/global/`.
