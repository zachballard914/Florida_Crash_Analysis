#--------------------------------
#Project:
#Florida Crash Severity Analysis

#Script:
#data_quality_assessment.py

#Purpose:
#Evaluate the completeness, uniqueness, and overall quality of the 2022 Florida crash dataset prior to analysis.

#Author:
#Zachary Ballard
#---------------------------------

from  pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FOLDER = PROJECT_ROOT / "Data"

FILE_PATH = DATA_FOLDER / "florida_crashes_raw_2022.csv"

df = pd.read_csv(FILE_PATH, low_memory=False)

print("=" * 70)
print("Florida Crash Data Quality Report")
print("=" * 70)

print("\nDataset Summary")
print("-" * 70)
print(f"Dataset: {FILE_PATH.name}")
print(f"Rows:    {len(df):,}")
print(f"Columns: {len(df.columns):,}")

duplicate_rows = df.duplicated().sum()
duplicate_crashes = df["CRASH_NUMBER"].duplicated().sum()

print("\n" + "-" * 70)
print("UNIQUENESS")
print("-" * 70)
print(f"Duplicate Rows:          {duplicate_rows:,}")
print(f"Duplicate Crash Numbers: {duplicate_crashes:,}")

missing_count = df.isna().sum()
missing_percent = (missing_count / len(df)) *100

missing_report = pd.DataFrame(
    {
        "Column": df.columns,
        "Missing Count": missing_count.values,
        "Missing Percent": missing_percent.values
    }
)

missing_report = missing_report[
    missing_report["Missing Count"] > 0
].sort_values(
    by="Missing Percent",
    ascending=False
)

fully_missing_columns = (
    missing_report["Missing Count"] == len(df)
).sum()

print("\n" + "-" * 70)
print("MISSING VALUE SUMMARY")
print("-" * 70)

print(f"Columns with Missing Values: {len(missing_report):,}")
print(f"Complete Columns:            {len(df.columns) - len(missing_report):,}\n")

print(
    missing_report.to_string(
        index=False,
        formatters={
            "Missing Count": "{:,}".format,
            "Missing Percent": "{:.2f}%".format
        }
    )
)

df["CRASH_DATE"] = pd.to_datetime(
    df["CRASH_DATE"],
    unit="ms",
    errors="coerce"
)

print("\n" + "-" * 70)
print("DATE VALIDITY")
print("-" * 70)

invalid_dates =df["CRASH_DATE"].isna().sum()
start_date = df["CRASH_DATE"].min()
end_date = df["CRASH_DATE"].max()

print(f"Earliest Crash Date: {start_date:%Y-%m-%d}")
print(f"Latest Crash Date:   {end_date:%Y-%m-%d}")
print(f"Invalid Dates:       {invalid_dates:,}")

coordinate_complete = (
    df["LATITUDE"].notna()
    & df["LONGITUDE"].notna()
)
coordinate_percent = coordinate_complete.mean() * 100
missing_coordinates = (~coordinate_complete).sum()
print("\n" + "-" * 70)
print("Geographic Completeness")
print("-" * 70)
print(f"Complete Coordinates: {coordinate_complete.sum():,}")
print(f"Missing Coordinates: {missing_coordinates:,}")
print(f"\nCoordinate Coverage: {coordinate_percent:.2f}%")

print("\n" + "-" * 70)
print("INITIAL QUALITY ASSESSMENT")
print("-" * 70)

if duplicate_rows == 0:
    print("PASS    No fully duplicated rows detected.")
else:
    print(f"WARNING {duplicate_rows:,} fully duplicated rows detected.")

if duplicate_crashes == 0:
    print("PASS    CRASH_NUMBER is unique.")
else:
    print(
        f"WARNING {duplicate_crashes:,} duplicated "
        "CRASH_NUMBER values detected."
    )

if invalid_dates == 0:
    print("PASS    All crash dates were successfully parsed.")
else:
    print(f"WARNING {invalid_dates:,} crash dates could not be parsed.")

if (
    start_date.year == 2022
    and end_date.year == 2022
):
    print("PASS    Crash dates fall within the expected 2022 period.")
else:
    print("WARNING Crash dates extend outside the expected 2022 period.")

if fully_missing_columns == 0:
    print("PASS    No columns are completely empty.")
else:
    print(
        f"REVIEW    {fully_missing_columns:,} columns are completely empty "
        "and should be excluded or documented."
    )

print("-" * 70)
print("END OF DATA QUALITY REPORT")
print("-" * 70)

#------------------------------------------
# Overall Data Quality

# Overall Assessment
# The dataset demonstrates excellent quality for analysis.

# Highlights
# - No duplicate records
# - Unique crash identifiers
# - Complete coordinate coverage
# - Valid crash dates
# - 22 columns contain missing values
# - 2 columns are completely empty and should be excluded

# Recommendation:
# Proceed to exploratory analysis
