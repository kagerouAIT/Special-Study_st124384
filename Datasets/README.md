# Datasets

The data files are not in this repository. Download them from Kaggle
([M5 Forecasting - Accuracy](https://www.kaggle.com/competitions/m5-forecasting-accuracy/data)).
You need a Kaggle account, and you must accept the competition rules first.

Put these 3 files in this folder:

| File | Used by |
|---|---|
| `sales_train_evaluation.csv` | `Special_course_v2.2.ipynb` (through `src/data_prep.py`), `SS_result_Analysis_EN.ipynb` |
| `calendar.csv` | `Special_course_v2.2.ipynb` (through `src/data_prep.py`), `SS_result_Analysis_EN.ipynb` |
| `sell_prices.csv` | `Special_course_v2.2.ipynb`, `SS_result_Analysis_EN.ipynb` |

With the Kaggle CLI:

```
kaggle competitions download -c m5-forecasting-accuracy
```

Then unzip the download and copy the 3 files here. The other files in the download
(`sales_train_validation.csv`, `sample_submission.csv`) are not used.
