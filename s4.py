import pandas as pd
from pathlib import Path
dataset_candidates = [
    Path(__file__).with_name("Titanic.csv"),
    Path.home() / "Documents" / "Titanic.csv",
]
dataset_path = next((path for path in dataset_candidates if path.is_file()), None)

if dataset_path is None:
    raise FileNotFoundError(
        "Titanic.csv was not found in the script directory or Documents folder."
    )

df = pd.read_csv(dataset_path)

# 1. Display first 10 records
print("First 10 Records:")
print(df.head(10))

# 2. Number of rows
print("\nNumber of Rows:")
print(df.shape[0])

# 3. Number of columns
print("\nNumber of Columns:")
print(df.shape[1])