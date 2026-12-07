# Final predictor and weight specification (locked 2026-12-07 08:42 UTC)

Machine-readable copy: `locked_spec.json` (weights, means, standard deviations, imputation medians, basin intercepts, thresholds) and `locked_spec_weights.csv`.

**Population.** Open-ocean precursor: an ERA5-tracked 850-hPa cyclonic-vorticity maximum whose centre is over ocean and ≥ 300 km from land,
48 h or 72 h before the time being forecast. **Predictors.** 17 ocean-only averages in a 15° box centred on the precursor (within 5° of the
centre unless stated). **Score.** z = intercept + basin intercept + Σ weight × (value − mean) / sd; probability = 1 / (1 + e^(−z)) for genesis and
Cat 3+; z is the lifetime peak wind in knots for the ridge model. Fitted on seasons 2005–2015 in five basins, unweighted.

| Predictor | Genesis 48 h | Genesis 72 h | Cat 3+ 48 h | Cat 3+ 72 h | Peak wind 48 h (kt) | Peak wind 72 h (kt) | Mean (genesis 48 h sample) | SD |
|---|---|---|---|---|---|---|---|---|
| SST minus tropical-ocean mean (K) | +1.21 | +0.99 | +0.16 | +0.13 | +4.16 | +4.06 | 1.35 | 0.83 |
| Relative humidity 700–500 hPa (%) | +0.76 | +0.79 | −0.00 | −0.02 | −0.10 | +0.14 | 70.77 | 12.19 |
| Relative humidity 850 hPa (%) | +0.01 | +0.32 | +0.00 | −0.13 | −1.29 | −2.83 | 84.37 | 5.86 |
| Specific humidity 850 hPa (g/kg) | +0.88 | +0.73 | +0.19 | +0.19 | +4.19 | +3.51 | 12.49 | 0.96 |
| T850 − T500 (K) | +0.70 | +0.28 | +0.10 | +0.11 | +0.12 | +1.38 | 22.30 | 0.78 |
| Temperature 200 hPa (K) | −0.59 | −0.55 | +0.03 | +0.03 | +1.42 | +1.91 | 220.33 | 1.08 |
| MSLP, inner 2.5° minus 5–7.5° ring (hPa) | −0.67 | −0.29 | +0.23 | +0.08 | +5.48 | +2.24 | −1.41 | 0.93 |
| Cyclonic vorticity 850 hPa, 5° (1e-5/s) | −0.88 | −0.12 | +0.11 | +0.05 | +3.19 | +1.36 | 1.77 | 0.91 |
| Cyclonic vorticity 850 hPa, inner 2.5° (1e-5/s) | +1.31 | +0.31 | −0.08 | +0.02 | −1.12 | +0.40 | 4.71 | 1.73 |
| Cyclonic vorticity 500 hPa, inner 2.5° (1e-5/s) | +1.04 | +0.90 | −0.02 | −0.03 | +0.80 | −0.43 | 2.06 | 2.00 |
| Divergence 850 hPa (1e-5/s) | −0.27 | −0.13 | +0.03 | +0.12 | −0.30 | +2.54 | −0.30 | 0.32 |
| Divergence 200 hPa (1e-5/s) | −0.24 | −0.10 | −0.09 | −0.08 | −2.82 | −0.87 | 0.96 | 0.81 |
| Wind shear 200–850 hPa (m/s) | −1.10 | −0.51 | −0.09 | −0.23 | −2.06 | −4.17 | 8.29 | 5.53 |
| Wind shear 500–850 hPa (m/s) | −0.32 | −0.08 | +0.12 | +0.13 | +3.09 | +3.52 | 3.85 | 2.46 |
| Zonal wind 850 hPa (m/s) | −0.01 | −0.05 | −0.07 | −0.00 | −2.99 | −1.98 | −1.76 | 3.30 |
| Zonal wind 200 hPa (m/s) | −0.78 | −0.20 | +0.00 | +0.07 | +0.53 | +1.83 | −3.07 | 7.44 |
| 10-m wind speed (m/s) | +0.18 | +0.20 | −0.13 | −0.14 | −3.96 | −2.92 | 6.22 | 1.40 |

Weights are per standard deviation of the predictor (log-odds for the classifiers, knots for peak wind). Means and SDs differ slightly between
models; the exact values for each are in `locked_spec.json`.

| Model | Regularisation | Training events | Intercept | NA | EP | WP | SI | SP | Threshold (from 2016–2020) |
|---|---|---|---|---|---|---|---|---|---|
| genesis, 48 h | logit C=1.0 | 990 | −1.33 | +0.94 | +0.77 | +0.11 | −0.81 | −1.12 | 0.442 |
| genesis, 72 h | logit C=0.3 | 739 | −0.52 | +0.82 | +0.60 | +0.18 | −0.66 | −0.80 | 0.336 |
| cat3, 48 h | logit C=0.03 | 411 | −0.43 | −0.42 | −0.50 | +0.62 | +0.00 | +0.33 | 0.345 |
| cat3, 72 h | logit C=0.03 | 351 | −0.46 | −0.54 | −0.53 | +0.53 | −0.03 | +0.72 | 0.484 |
| peak_wind, 48 h | ridge a=100.0 | 411 | +85.77 | −5.59 | −8.63 | +11.26 | −0.63 | +7.65 | – |
| peak_wind, 72 h | ridge a=100.0 | 351 | +84.89 | −10.54 | −7.26 | +8.61 | −0.29 | +12.60 | – |

Basin columns are the per-basin intercepts added to the universal score. Cat 3+ and peak-wind models showed no skill on the blind test and
should not be used for decisions.
