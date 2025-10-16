import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import kagglehub
from pathlib import Path
cache_path = kagglehub.dataset_download(
    "khushikyad001/finance-and-economics-dataset-2000-present"
)

# Find a CSV under the cache directory
csvs = list(Path(cache_path).rglob("*.csv"))
if not csvs:
    raise FileNotFoundError(f"No CSV files found under {cache_path}")
csv_path = csvs[0]  # or choose by name if multiple


df = pd.read_csv(csv_path)