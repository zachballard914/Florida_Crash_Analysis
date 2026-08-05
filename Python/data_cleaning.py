#--------------------------------------

# Project:
# Florida Crash Severity Analysis

# Script:
# data_cleaning.py

# Purpose:
# Clean and preprocess the Florida crash dataset for analysis.

# Author:
# Zachary Ballard

#---------------------------------------

from  pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_ROOT / "Data"

RAW_FILE = DATA_FOLDER / "Raw" / "florida_crashes_raw_2022.csv"

PROCESSED_FILE = (
    DATA_FOLDER
    / "Processed" 
    / "florida_crashes_cleaned_2022.csv"
)

#print(RAW_FILE)
#print(RAW_FILE.exists())

df = pd.read_csv(RAW_FILE, low_memory=False)

print("BEFORE_CLEANING")
missing_count = df.isna().sum()

fully_empty_columns = missing_count[missing_count == len(df)].index.tolist()
print("\nCOLUMNS TO REMOVE")
for column in fully_empty_columns:
    print(f"- {column}")
print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns):,}")

df_cleaned = df.drop(columns=fully_empty_columns)
print("\nAFTER_CLEANING")
print(f"Rows: {len(df_cleaned):,}")
print(f"Columns: {len(df_cleaned.columns):,}")

df_cleaned.to_csv(PROCESSED_FILE, index=False)

print(f"\nProcessed dataset saved to:")
print(PROCESSED_FILE)



