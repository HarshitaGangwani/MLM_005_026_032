"""Download original Michigan Surveys microdata from Kaggle into this folder.
Run: python -m pip install kagglehub && python download_dataset.py
"""
from pathlib import Path
import kagglehub

source = "jamesbailey0/michigan-consumer-surveys-microdata-1978-2025"
folder = Path(kagglehub.dataset_download(source))
files = list(folder.rglob("*.csv"))
if not files:
    raise FileNotFoundError("CSV file was not found in Kaggle dataset")
print("Dataset downloaded:", files[0])
print("Source: https://www.kaggle.com/datasets/" + source)
