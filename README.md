# Evaluating the Effect of Price, Event, and SNAP Variables on Item-Level Food Demand Forecasting: A Comparison of SARIMAX and LSTM

Code and results for the Special Study report of the same title (Tairo Kageyama,
Asian Institute of Technology).

## Overview

The study forecasts the sales of 10 items of the FOODS_3 department of the M5 dataset
(sales summed over all 10 stores), monthly (1 month ahead, `M_h1`) and daily (7 days ahead, `D_h7`),
with a rolling-origin evaluation over a 13-month test period.

- **RQ:** Does adding the attached variables of M5 (price, events/holidays and SNAP) improve forecast
  accuracy compared to using only past sales (and seasonal features)?
- **SQ1:** In which model (SARIMA → SARIMAX, LSTM) and which granularity (monthly, daily) does the improvement occur?
- **SQ2:** Which variable is effective among price, events and holidays, and SNAP?
- **SQ3:** Which item characteristics are associated with forecast accuracy?
- **SQ4:** Does SARIMA actually capture the seasonality?

| | Monthly | Daily |
|---|---|---|
| Training period | Feb 2011 – Mar 2015 (50 months) | 1 Feb 2011 – 31 Mar 2015 (1,520 days) |
| Test period | Apr 2015 – Apr 2016 (13 months) | 1 Apr 2015 – 30 Apr 2016 (396 days) |

Items: FOODS_3_586, 252, 555, 714, 694, 587, 226, 635, 541, 808.
Datasets: ① sales only (with seasonal features), ② ① + M5 attached variables.
Main comparisons: SARIMA (①) → SARIMAX (②) and LSTM (①) → LSTM (②).
Benchmarks: seasonal naive, Holt, Holt-Winters, ARIMA.

**Random seeds:** LSTM results are the average of 3 seeds: **42, 123, 2024** (`SEEDS` in the notebooks).

## Setup

Python 3.10 (the results were made with 3.10.6; see `results_v2.1/environment.txt` and
`results_v2.2/environment.txt` for the versions of the main packages).

```
pip install -r requirements.txt
```

## Data

The M5 CSV files are not in this repository. Download them from Kaggle
([M5 Forecasting - Accuracy](https://www.kaggle.com/competitions/m5-forecasting-accuracy/data))
and put these files in `Datasets/`:

- `sales_train_evaluation.csv`
- `calendar.csv`
- `sell_prices.csv`

See [Datasets/README.md](Datasets/README.md) for details.

## Notebooks and how to run

Run the notebooks from the repository root, in this order:

| Step | Notebook | What it does | Writes to |
|---|---|---|---|
| 1 | `Special_course_v2.1_EN.ipynb` | **Hyperparameter tuning.** Selects the ARIMA/SARIMA orders with `auto_arima` (AIC, stepwise; p, q ≤ 2, P, Q ≤ 1, d by KPSS, monthly D from the seasonal strength) and runs the LSTM grid search (24 settings per item and granularity; units, lookback, dropout, learning rate). It also runs the experiments once. | `results_v2.1/` |
| 2 | `Special_course_v2.2.ipynb` | **Final experiments.** Does not search again: it reads the orders (`arima_orders.csv`) and the LSTM settings (`lstm_best_params.csv`) selected in v2.1, and runs all models, tests and robustness checks. | `results_v2.2/` |
| 3 | `SS_result_Analysis_EN.ipynb` | Analysis: tables and figures for the report. | `analysis_outputs/`, `figures_appendix/` |

- The order selection and the grid search were run in v2.1, and v2.2 uses their results.
- `Special_course_v2.1_EN.ipynb` and `Special_course_v2.2.ipynb` are English translations of the notebooks
  that were run. Only the comments, the text and the printed outputs were translated; the code is the
  same. Figures in the saved outputs still have Japanese labels, because they were not run again.
- The files in `results_v2.1/` and `results_v2.2/` were written by the original notebooks. Text labels in
  them (for example `No significant difference`) were translated to the labels that the English notebooks
  write; the numbers were not changed.
- `results_v2.1/` and `results_v2.2/` contain the files that the next step reads, so you can start
  from any step. Running a step overwrites the files in its output folder.
- `SS_result_Analysis_EN.ipynb` reads the code of `Special_course_v2.2.ipynb` to check the unit of the
  price coefficients, so keep that file name.

## Results and the report

Files in `results_v2.2/` are written by `Special_course_v2.2.ipynb`. Files in `analysis_outputs/` and
`figures_appendix/` are written by `SS_result_Analysis_EN.ipynb`. "Section" means the section heading
in `SS_result_Analysis_EN.ipynb` where the figure or table is shown without being saved.

| Report | File / section |
|---|---|
| Table 3.5 (orders) | `results_v2.2/arima_orders.csv`; section "Model settings for each SKU" |
| Table 3.6 (LSTM search range) | `MONTHLY_GRID`, `DAILY_GRID` in `Special_course_v2.1_EN.ipynb`; results in `results_v2.1/lstm_gridsearch_results.csv`, selected settings in `results_v2.1/lstm_best_params.csv` |
| Figure 4.1 | `analysis_outputs/fig_heatmap_wmape_sku_model.png` |
| Figure 4.2 | `analysis_outputs/fig_sales_dropped_skus.png` |
| Figure 4.3 | Section "Mean over all items (reference)" (source: `results_v2.2/per_sku_metrics.csv`) |
| Figure 4.4 | `analysis_outputs/fig_heatmap_mase_sku_model_ds1.png` |
| Table 4.1 | `results_v2.2/rq_main_tests.csv` |
| Figure 4.5 | `analysis_outputs/robustness_fixed_order_by_sku.csv`; section "Robustness check (fixed orders)" |
| Figure 4.6 | Section "①→② difference" |
| Figure 4.7 | Section "Training error and test error side by side per item" (source: `results_v2.2/train_vs_test_wmape.csv`) |
| Figures 4.8, 4.9 | `analysis_outputs/coefficients_second_daily.csv` |
| Figure 4.10 | `analysis_outputs/fig_test_period_price_by_sku.png` |
| Figure 4.11 | `analysis_outputs/fig_spearman_features_wmape_10sku.png` |
| Figures 4.12, 4.13 | `analysis_outputs/fig_arima_vs_sarima_monthly.png`, `fig_arima_vs_sarima_daily.png` |
| Tables A.1, A.2 | `analysis_outputs/price_known_summary.csv`, `price_known_by_sku.csv` |
| Figures A.1, A.2 | `figures_appendix/fig_A_lstm_learning_curves_monthly.png`, `..._daily.png` |
| Table A.4 | `results_v2.2/dmonth_vs_mh1.csv` |
| Table A.5, Figure A.3 | `analysis_outputs/snap_holiday_gain_summary.csv`, `fig_snap_holiday_contribution_main.png` |
| Figure A.4 | `analysis_outputs/fig_price_coef_main_vs_aligned.png` |

Table A.3 (comparison with a previous study) has no data file.

## Folders

| Folder | Contents |
|---|---|
| `Datasets/` | M5 data (download it yourself, see above) |
| `src/` | `data_prep.py` (paths to the data), `arima_timeout.py` (`auto_arima` with a timeout, used by v2.1) |
| `results_v2.1/` | Output of v2.1 that v2.2 reads: orders, LSTM search results and selected settings, results to compare with, and `environment.txt` |
| `results_v2.2/` | Output of v2.2 that the analysis notebook reads, `dmonth_vs_mh1.csv` (Table A.4) and `environment.txt` |
| `analysis_outputs/`, `figures_appendix/` | Output of `SS_result_Analysis_EN.ipynb` (`figures_appendix/` is created when it runs) |
| `V2/` | `experiment_results_v3.csv`: a preliminary result that v2.1 and v2.2 compare with |

## Notes

- The figures use the Meiryo font (Windows). On other systems, matplotlib prints a warning and
  uses a fallback font; the notebooks still run.
