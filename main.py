"""
Student Performance Analyzer - run the whole project:

    python main.py          -> full pipeline (all 7 parts) and saves outputs
    python main.py menu     -> interactive menu (Part 1)
"""
import os
import sys

import pandas as pd

import analysis as an
import charts
import functions_oop
import loader
import part1_python_core as part1
from make_report import make_report

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")
OUT = os.path.join(BASE, "output")
os.makedirs(OUT, exist_ok=True)


def banner(text):
    print("\n" + "=" * 70 + f"\n{text}\n" + "=" * 70)


def run_pipeline():
    # ---------------------------------------------------------- Parts 1 & 2
    part1.basics_demo()
    functions_oop.demo()

    # ---------------------------------------------------------- Part 3: load
    banner("PART 3 - Loading data")
    raw = loader.load_csv(os.path.join(DATA, "student_performance.csv"))
    dept = loader.load_csv(os.path.join(DATA, "department_info.csv"))
    if raw is None or dept is None:
        print("Cannot continue without data files.")
        return

    # ---------------------------------------------------------- Part 5/6: raw
    banner("PART 5 - Exploring RAW data")
    an.explore(raw)

    banner("PART 6 - EDA on raw data")
    an.basic_eda(raw)
    raw_num = loader.convert_numeric(raw)
    print("\nMissing values BEFORE cleaning:\n", an.missing_report(raw_num))
    print("\nOutliers (IQR) in RAW data  {column: (low, high, count)}:")
    for k, v in an.iqr_outliers(raw_num, loader.NUMERIC_COLS).items():
        print(f"   {k:<22} {v}")
    charts.save_outlier_boxplots(raw_num, os.path.join(OUT, "outlier_boxplots.png"))

    # ---------------------------------------------------------- Part 5: clean
    banner("PART 5 - Cleaning")
    df, log = loader.clean_data(raw)
    for k, v in log.items():
        print(f"   {k}: {v}")
    print("\nMissing values AFTER cleaning:",
          "none" if an.missing_report(df).empty else an.missing_report(df).to_dict())

    df = an.add_performance_columns(df)
    df = an.merge_department_info(df, dept)
    print("\nTop 10 students:\n", an.top_students(df, 10).to_string(index=False))
    for col in ["Department", "Section", "Gender"]:
        print(f"\nGroup by {col}:\n", an.group_summary(df, col))
    print("\nGrade counts:\n", df["Grade"].value_counts())
    print("\nPass / Fail:\n", df["Result"].value_counts())

    # ---------------------------------------------------------- Part 4: NumPy
    an.numpy_demo(df)

    # ---------------------------------------------------------- Part 6: stats
    banner("PART 6 - Statistics")
    print("Statistics of Average:", an.central_stats(df))
    corr, cov = an.correlation_covariance(df)
    print("\nCorrelation:\n", corr, "\n\nCovariance:\n", cov)
    print("\nOutliers (IQR) AFTER cleaning:")
    for k, v in an.iqr_outliers(df, ["Study_Hours_Per_Week", "Average"]).items():
        print(f"   {k:<22} {v}")

    # ---------------------------------------------------------- Part 2: OOP on real data
    banner("PART 2 - OOP on real data (first 5 students)")
    for s in functions_oop.build_student_objects(df.head(5)):
        print(s)

    # ---------------------------------------------------------- Part 3/7: outputs
    banner("PART 3 & 7 - Saving outputs")
    loader.save_cleaned_csv(df, os.path.join(OUT, "cleaned_students.csv"))
    summary = an.build_summary(df)
    loader.export_summary_json(summary, os.path.join(OUT, "summary.json"))
    charts.save_dashboard(df, os.path.join(OUT, "dashboard.png"))
    charts.save_correlation_chart(df, os.path.join(OUT, "correlation_heatmap.png"))
    at_risk = an.at_risk_students(df)
    at_risk[["Student_ID", "Name", "Department", "Attendance_Pct", "Average"]].to_csv(
        os.path.join(OUT, "at_risk_students.csv"), index=False)
    make_report(df, summary, os.path.join(OUT, "project_report.png"))

    banner("DONE - check the output/ folder")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "menu":
        part1.menu(part1.load_students_from_csv(os.path.join(OUT, "cleaned_students.csv")))
    else:
        run_pipeline()
