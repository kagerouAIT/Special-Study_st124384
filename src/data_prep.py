"""Paths to the M5 data files.

Special_course_v2.1_EN.ipynb and Special_course_v2.2.ipynb use only SALES_PATH and
CALENDAR_PATH from this module. The item selection, the data split and the features
are defined in the notebooks themselves.

Data source: M5 Forecasting - Accuracy (Kaggle). See Datasets/README.md.
"""
import os

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
DATASETS_DIR = os.path.join(THIS_DIR, "..", "Datasets")
SALES_PATH = os.path.join(DATASETS_DIR, "sales_train_evaluation.csv")
CALENDAR_PATH = os.path.join(DATASETS_DIR, "calendar.csv")
