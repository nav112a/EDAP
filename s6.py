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

print("Passengers in Each Class:")
print(df['pclass'].value_counts().sort_index())