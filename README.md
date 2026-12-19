# USD/KZT & USD/UZS Volatility and Anomaly Analysis

Exploratory quantitative finance project analyzing daily exchange rate behavior, volatility, and cross-currency co-movement for **USD/KZT** (`USDKZT=X`) and **USD/UZS** (`USDUZS=X`) using data downloaded from Yahoo Finance via `yfinance` (from `2021-01-01`).

## Data Quality & Anomaly Detection

During return diagnostics, `USD/UZS` exhibited extreme daily jumps (`|return| > 0.02`), primarily driven by alternating feed artifacts in late 2026 (42 flagged anomaly days), alongside an isolated structural jump in mid-2023.

![USD/UZS Exchange Rate: Raw Data & Detected Feed Anomalies](usd_uzs_anomalies.png)

## Raw vs. Cleaned Comparison

| Metric | Raw Data | Cleaned Data |
| :--- | :---: | :---: |
| **USD/UZS Annualized Volatility** | 9.83% | 5.98% |
| **Correlation with USD/KZT** | — | 0.26 |
| **Flagged USD/UZS Anomalies** | 42 days | Removed |

## Conclusion

Filtering out the 42 feed-anomaly observations substantially reduces the apparent annualized volatility of `USD/UZS` (from **9.83%** to **5.98%**) and prevents distorted risk estimates. After cleaning, the correlation coefficient with `USD/KZT` reaches **0.26**, indicating moderate positive co-movement rather than tight coupling.

## Project Structure

- `Data.prep.py` — data preparation and helper structures
- `analysis.py` — return calculations, anomaly filtering, and chart export
- `usd_uzs_anomalies.png` — visualization of raw `USD/UZS` quotes and detected anomalies
- `README.md` — project summary and results