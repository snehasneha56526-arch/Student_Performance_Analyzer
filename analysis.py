"""
Parts 4, 5, 6 - NumPy, Pandas analysis, EDA and statistics
"""
import numpy as np
import pandas as pd

from functions_oop import calculate_grade

SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]


# ----------------------------------------------------------------- Part 4
def numpy_demo(df):
    """Part 4: 2-D arrays, reshape, axis statistics, broadcasting."""
    print("\n=== Part 4: NumPy ===")
    marks = df[SUBJECTS].to_numpy()
    print("Shape:", marks.shape, "| Dimensions:", marks.ndim)

    first_100 = marks[:100]
    reshaped = first_100.reshape(50, 10)           # 100 x 5 = 500 values = 50 x 10
    print("Reshaped first 100 students ->", reshaped.shape)

    print("Mean per subject (axis=0):", dict(zip(SUBJECTS, marks.mean(axis=0).round(1))))
    print("Max per subject  (axis=0):", dict(zip(SUBJECTS, marks.max(axis=0))))
    print("Min per subject  (axis=0):", dict(zip(SUBJECTS, marks.min(axis=0))))
    print("Mean of first 3 students (axis=1):", marks.mean(axis=1)[:3].round(1))

    grace = np.minimum(marks + 5, 100)             # broadcasting: scalar added to whole array
    print("Before grace (student 1):", marks[0], "\nAfter  grace (student 1):", grace[0])
    print("Highest mark after grace:", grace.max(), "(capped at 100)")
    return marks, grace


# ----------------------------------------------------------------- Part 5
def explore(df):
    print("\n--- head ---");  print(df.head())
    print("\n--- tail ---");  print(df.tail())
    print("\n--- info ---");  df.info()
    print("\n--- describe ---"); print(df.describe().round(2))


def add_performance_columns(df):
    """Total, Average, Grade and Result columns."""
    df = df.copy()
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Average"] = (df["Total"] / len(SUBJECTS)).round(2)
    df["Grade"] = df["Average"].apply(calculate_grade)
    # Pass only if the student scored at least 40 in EVERY subject
    df["Result"] = np.where(df[SUBJECTS].min(axis=1) >= 40, "Pass", "Fail")
    return df


def top_students(df, n=10):
    return df.sort_values("Average", ascending=False).head(n)[
        ["Student_ID", "Name", "Department", "Section", "Total", "Average", "Grade"]]


def group_summary(df, column):
    return (df.groupby(column)
              .agg(Students=("Student_ID", "count"),
                   Avg_Marks=("Average", "mean"),
                   Pass_Rate=("Result", lambda r: (r == "Pass").mean() * 100))
              .round(2).sort_values("Avg_Marks", ascending=False))


def merge_department_info(df, dept_df):
    return df.merge(dept_df, on="Department", how="left")


# ----------------------------------------------------------------- Part 6
def basic_eda(df):
    print("\nShape:", df.shape)
    print("\nData types:\n", df.dtypes)
    print("\nUnique value counts:\n", df.nunique())


def missing_report(df):
    miss = df.isna().sum()
    return miss[miss > 0]


def iqr_outliers(df, columns):
    """Return {column: (lower_fence, upper_fence, number_of_outliers)}."""
    result = {}
    for col in columns:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        n = int(((df[col] < low) | (df[col] > high)).sum())
        result[col] = (round(low, 1), round(high, 1), n)
    return result


def central_stats(df, column="Average"):
    s = df[column]
    return {
        "mean": round(s.mean(), 2),
        "median": round(s.median(), 2),
        "mode": round(s.mode()[0], 2),
        "variance": round(s.var(), 2),
        "std": round(s.std(), 2),
        "p25": round(s.quantile(0.25), 2),
        "p50": round(s.quantile(0.50), 2),
        "p75": round(s.quantile(0.75), 2),
        "p90": round(s.quantile(0.90), 2),
    }


def correlation_covariance(df):
    cols = ["Study_Hours_Per_Week", "Attendance_Pct", "Average"]
    return df[cols].corr().round(3), df[cols].cov().round(2)


def at_risk_students(df):
    """Average < 40 OR attendance < 65 %."""
    return df[(df["Average"] < 40) | (df["Attendance_Pct"] < 65)]


def get_insights(df):
    """Compute the 5 insights used in the report and in summary.json."""
    corr_att = df["Attendance_Pct"].corr(df["Average"])
    corr_study = df["Study_Hours_Per_Week"].corr(df["Average"])
    low_att = df[df["Attendance_Pct"] < 65]["Average"].mean()
    high_att = df[df["Attendance_Pct"] >= 85]["Average"].mean()

    dept = df.groupby("Department")["Average"].mean().round(2)
    subj = df[SUBJECTS].mean().round(2)
    net = df.groupby("Internet_Access")["Average"].mean().round(2)
    risk = at_risk_students(df)

    return {
        "attendance_vs_marks": {
            "correlation": round(corr_att, 3),
            "avg_when_attendance_below_65": round(low_att, 2),
            "avg_when_attendance_85_plus": round(high_att, 2)},
        "study_hours_vs_marks_correlation": round(corr_study, 3),
        "best_department": {"name": dept.idxmax(), "average": dept.max(),
                            "all": dept.to_dict()},
        "weakest_subject": {"name": subj.idxmin(), "average": subj.min(),
                            "strongest": subj.idxmax(), "all": subj.to_dict()},
        "internet_access_effect": {
            "with_internet": net.get("Yes"), "without_internet": net.get("No"),
            "difference": round(net.get("Yes") - net.get("No"), 2)},
        "at_risk": {"count": int(len(risk)),
                    "percent": round(len(risk) / len(df) * 100, 1),
                    "low_average": int((df["Average"] < 40).sum()),
                    "low_attendance": int((df["Attendance_Pct"] < 65).sum())},
    }


def build_summary(df):
    return {
        "total_students": int(len(df)),
        "overall_average": round(df["Average"].mean(), 2),
        "pass_percentage": round((df["Result"] == "Pass").mean() * 100, 2),
        "grade_distribution": df["Grade"].value_counts().to_dict(),
        "statistics_of_average": central_stats(df),
        "department_average": df.groupby("Department")["Average"].mean().round(2).to_dict(),
        "subject_average": df[SUBJECTS].mean().round(2).to_dict(),
        "top_3_students": top_students(df, 3)[["Student_ID", "Name", "Average"]].to_dict("records"),
        "insights": get_insights(df),
    }
