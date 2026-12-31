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
df.columns = df.columns.str.lower()
print("First 10 Records:")
print(df.head(10))
print("\nNumber of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])
print("Number of Passengers:", len(df))
print("Number of Survivors:", df['survived'].sum())
print("Average Passenger Age:", df['age'].mean())