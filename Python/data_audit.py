from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_ROOT / "Data"

file_path = DATA_FOLDER / "florida_crashes_raw_2022.csv"

print("=" * 70)
print(f"FILE: {file_path.name}")
print("=" * 70)

df = pd.read_csv(file_path, low_memory=False)

print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns):,}")

print("\nCOLUMN NAMES")
for number, column in enumerate(df.columns, start=1):
    print(f"{number:>3}. {column}")

print(f"\nTotal Columns: {len(df.columns)}")
