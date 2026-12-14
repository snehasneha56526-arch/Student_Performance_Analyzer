"""
Part 7 - Create a one-page image report with key findings.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import charts


def make_report(df, summary, path):
    insights = summary["insights"]

    fig = plt.figure(figsize=(16, 10))
    fig.suptitle("Student Performance Analyzer - Final Report",
                 fontsize=20, fontweight="bold")

    grid = fig.add_gridspec(3, 3, height_ratios=[0.7, 2.2, 2.2])

    overview = fig.add_subplot(grid[0, :])
    overview.axis("off")
    overview.text(
        0.01, 0.70,
        f"Students: {summary['total_students']}    "
        f"Overall average: {summary['overall_average']}    "
        f"Pass percentage: {summary['pass_percentage']}%",
        fontsize=14, ha="left", va="center"
    )

    insight_axes = [
        fig.add_subplot(grid[1, 0]),
        fig.add_subplot(grid[1, 1]),
        fig.add_subplot(grid[1, 2]),
        fig.add_subplot(grid[2, 0]),
        fig.add_subplot(grid[2, 1]),
    ]

    attendance = insights["attendance_vs_marks"]
    insight_axes[0].axis("off")
    insight_axes[0].text(
        0.05, 0.82, "1. Attendance vs Marks", fontsize=13,
        fontweight="bold", transform=insight_axes[0].transAxes
    )
    insight_axes[0].text(
        0.05, 0.58,
        f"Correlation: {attendance['correlation']}\n"
        f"Attendance <65%: {attendance['avg_when_attendance_below_65']} avg\n"
        f"Attendance >=85%: {attendance['avg_when_attendance_85_plus']} avg",
        fontsize=11, transform=insight_axes[0].transAxes
    )

    best = insights["best_department"]
    insight_axes[1].axis("off")
    insight_axes[1].text(
        0.05, 0.82, "2. Best Department", fontsize=13,
        fontweight="bold", transform=insight_axes[1].transAxes
    )
    insight_axes[1].text(
        0.05, 0.58,
        f"{best['name']} has the highest average:\n{best['average']}",
        fontsize=11, transform=insight_axes[1].transAxes
    )

    weakest = insights["weakest_subject"]
    insight_axes[2].axis("off")
    insight_axes[2].text(
        0.05, 0.82, "3. Weakest Subject", fontsize=13,
        fontweight="bold", transform=insight_axes[2].transAxes
    )
    insight_axes[2].text(
        0.05, 0.58,
        f"{weakest['name']}: {weakest['average']} average\n"
        f"Strongest: {weakest['strongest']}",
        fontsize=11, transform=insight_axes[2].transAxes
    )

    internet = insights["internet_access_effect"]
    insight_axes[3].axis("off")
    insight_axes[3].text(
        0.05, 0.82, "4. Internet Access Effect", fontsize=13,
        fontweight="bold", transform=insight_axes[3].transAxes
    )
    insight_axes[3].text(
        0.05, 0.58,
        f"With internet: {internet['with_internet']} avg\n"
        f"Without internet: {internet['without_internet']} avg\n"
        f"Difference: {internet['difference']}",
        fontsize=11, transform=insight_axes[3].transAxes
    )

    risk = insights["at_risk"]
    insight_axes[4].axis("off")
    insight_axes[4].text(
        0.05, 0.82, "5. At-Risk Students", fontsize=13,
        fontweight="bold", transform=insight_axes[4].transAxes
    )
    insight_axes[4].text(
        0.05, 0.58,
        f"{risk['count']} students ({risk['percent']}%)\n"
        f"Low average: {risk['low_average']}\n"
        f"Low attendance: {risk['low_attendance']}",
        fontsize=11, transform=insight_axes[4].transAxes
    )

    top3_ax = fig.add_subplot(grid[2, 2])
    top_names = [f"{row['Name']} ({row['Average']})"
                 for row in summary["top_3_students"]]
    top3_ax.barh(range(len(top_names)), [row["Average"]
                                         for row in summary["top_3_students"]],
                 color=charts.BLUE)
    top3_ax.set_yticks(range(len(top_names)), top_names)
    top3_ax.invert_yaxis()
    top3_ax.set_title("Top 3 Students")
    top3_ax.set_xlabel("Average")
    top3_ax.grid(axis="x", alpha=0.25)

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(path, dpi=130)
    plt.close(fig)
    print(f"[OK] Saved project report -> {path}")
