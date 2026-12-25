# USD/KZT & USD/UZS Volatility and Anomaly Analysis

Exploratory data analysis project examining daily exchange rate behavior, volatility, and cross-currency co-movement for **USD/KZT** (`USDKZT=X`) and **USD/UZS** (`USDUZS=X`) using Yahoo Finance data alongside official central bank benchmarks (`cb_uzs_log`, `cb_kzt_log`).

## Data Quality & Anomaly Detection

During return diagnostics, `USD/UZS` exhibited extreme daily jumps (`|return| > 0.02`), primarily driven by alternating feed artifacts in late 2026 (42 flagged anomaly days), alongside an isolated structural shift.

![USD/UZS Exchange Rate: Raw Data & Detected Feed Anomalies](usd_uzs_anomalies.png)

## Raw vs. Cleaned Comparison

| Metric | Raw Data | Cleaned Data |
| :--- | :--- | :--- |
| **USD/UZS Annualized Volatility** | 9.83% | 5.98% |
| **Correlation with USD/KZT** | — | 0.26 |
| **Flagged USD/UZS Anomalies** | 42 days | Removed |

### Cross-Source Correlation Matrices (`compare.py`)

Daily log-return correlation matrices compare `raw` and `clean` series across `yf_uzs_log`, `yf_kzt_log`, `cb_uzs_log`, and `cb_kzt_log` (exported to `daily_corr_comparison.png`):

- **Within KZT:** `yf_kzt_log` and `cb_kzt_log` stay tightly aligned (~0.69 in both `raw` and `clean`).
- **Cross-currency (UZS vs. KZT):** Same-day correlations remain weak near zero, and preprocessing (`clean`) shifts individual pairs slightly (e.g., `yf_uzs_log` with `cb_uzs_log`) without overturning the overall matrix structure.
- **Lead/Lag sanity check:** A lag scan (`lag` in `-2, -1, 0, 1, 2`) on `cb_uzs_log` shifted against `cb_kzt_log` checks whether one series trails the other before drawing conclusions about timing.

## Conclusion

### 1. First Check: `USD/UZS` Anomalies & Volatility (`analysis.py`)
Filtering out the 42 feed-anomaly observations in `USD/UZS` substantially reduces its apparent annualized volatility (from **9.83%** to **5.98%**) and prevents distorted risk estimates. After cleaning, the summary cross-currency correlation with `USD/KZT` sits at **0.26**.

### 2. Second Check: Cross-Source Correlation & Lag Analysis (`compare.py`)
- **Same-day correlations (`raw` vs. `clean`):** Strong co-movement is concentrated within KZT (`yf_kzt_log` and `cb_kzt_log` around **0.69**), while cross-currency pairs (`UZS` vs. `KZT`) remain weak near zero. Cleaning shifts individual pairwise cells slightly (e.g., `yf_uzs_log` with `cb_uzs_log`) without overturning the overall matrix structure.
- **Lag check (`-2` to `+2` days):** Shifting `cb_uzs_log` against `cb_kzt_log` serves only as a timing sanity check for calendar or publication offsets, not proof of causality or a confirmed lead/lag effect.
- **Data-source takeaway:** Together with the 42 flagged feed anomalies, the weak same-day cross-source alignment on `UZS` means `yf` should not be treated as interchangeable with `cb` without data-quality checks, though correlation matrices and lag scans alone do not prove systemic unreliability of `yf`.

## Project Structure

- `Data.prep.py` – data preparation and helper structures
- `analysis.py` – return calculations, anomaly filtering, and chart export
- `compare.py` – side-by-side `raw` vs. `clean` correlation heatmaps (`daily_corr_comparison.png`) and lag check
- `usd_uzs_anomalies.png` – visualization of raw `USD/UZS` quotes and detected anomalies
- `daily_corr_comparison.png` – side-by-side correlation matrices for `raw` and `clean` log returns
- `README.md` – project summary and results