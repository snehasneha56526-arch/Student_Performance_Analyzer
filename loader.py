"""
Part 3 - Files and exceptions
-----------------------------
Loading, cleaning and saving data.
"""
import json
import os

import pandas as pd

NUMERIC_COLS = ["Attendance_Pct", "Study_Hours_Per_Week",
                "Math", "Python", "Statistics", "DBMS", "English"]
SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]


def load_csv(path):
    """Read a CSV with try / except / else / finally.

    Returns a DataFrame, or None if the file could not be read.
    NOTE: the word 'None' in Extracurricular is a real category (no activity),
    so we stop pandas from treating it as a missing value.
    """
    df = None
    try:
        df = pd.read_csv(path, keep_default_na=False, na_values=[""])
    except FileNotFoundError:
        print(f"[ERROR] File not found: {path}")
    except pd.errors.EmptyDataError:
        print(f"[ERROR] File is empty: {path}")
    except pd.errors.ParserError as err:
        print(f"[ERROR] Could not parse file: {err}")
    else:
        print(f"[OK] Loaded {len(df)} rows and {df.shape[1]} columns from {os.path.basename(path)}")
    finally:
        print(f"[INFO] Finished reading attempt for {os.path.basename(path)}")
    return df


def convert_numeric(df):
    """Convert numeric columns; bad text values become NaN (and are reported)."""
    df = df.copy()
    for col in NUMERIC_COLS:
        try:
            df[col] = pd.to_numeric(df[col])
        except (ValueError, TypeError):
            bad = pd.to_numeric(df[col], errors="coerce").isna().sum() - df[col].isna().sum()
            print(f"[WARN] {col}: {bad} bad value(s) converted to NaN")
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def clean_data(df):
    """Fix every known data issue. Returns (cleaned_df, log_dict)."""
    log = {}
    df = convert_numeric(df)

    # 1. duplicates
    before = len(df)
    df = df.drop_duplicates().reset_index(drop=True)
    log["duplicates_removed"] = before - len(df)

    # 2. text columns: remove spaces, fix case
    df["Name"] = df["Name"].str.strip().str.title()
    df["Gender"] = df["Gender"].replace("", pd.NA).str.strip().str.title()
    log["gender_missing_set_to_Unknown"] = int(df["Gender"].isna().sum())
    df["Gender"] = df["Gender"].fillna("Unknown")
    df["Parental_Education"] = df["Parental_Education"].replace("", pd.NA).str.strip()
    log["parental_education_missing_set_to_Unknown"] = int(df["Parental_Education"].isna().sum())
    df["Parental_Education"] = df["Parental_Education"].fillna("Unknown")
    df["Extracurricular"] = df["Extracurricular"].replace("", pd.NA).fillna("None")

    # 3. impossible values -> NaN (then filled with the median below)
    bad_attendance = (df["Attendance_Pct"] < 0) | (df["Attendance_Pct"] > 100)
    log["attendance_outliers_fixed"] = int(bad_attendance.sum())
    df.loc[bad_attendance, "Attendance_Pct"] = float("nan")

    bad_hours = (df["Study_Hours_Per_Week"] < 0) | (df["Study_Hours_Per_Week"] > 60)
    log["study_hours_outliers_fixed"] = int(bad_hours.sum())
    df.loc[bad_hours, "Study_Hours_Per_Week"] = float("nan")

    bad_marks = {}
    for col in SUBJECTS:
        mask = (df[col] < 0) | (df[col] > 100)
        bad_marks[col] = int(mask.sum())
        df.loc[mask, col] = float("nan")
    log["subject_mark_outliers_fixed"] = bad_marks

    bad_stats = df["Statistics"] < 10          # e.g. 0 or 2 = data entry errors
    log["statistics_extreme_fixed"] = int(bad_stats.sum())
    df.loc[bad_stats, "Statistics"] = float("nan")

    # 4. missing numeric values -> median of that column
    filled = {}
    for col in NUMERIC_COLS:
        n = int(df[col].isna().sum())
        if n:
            df[col] = df[col].fillna(df[col].median())
            filled[col] = n
    log["numeric_missing_filled_with_median"] = filled

    # 5. dates stored as text dd-mm-yyyy
    df["Exam_Date"] = pd.to_datetime(df["Exam_Date"], format="%d-%m-%Y")
    return df, log


def save_cleaned_csv(df, path):
    df.to_csv(path, index=False)
    print(f"[OK] Saved cleaned data -> {path}")


def export_summary_json(summary, path):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=4, default=str)
    except OSError as err:
        print(f"[ERROR] Could not write JSON: {err}")
    else:
        print(f"[OK] Saved summary -> {path}")
