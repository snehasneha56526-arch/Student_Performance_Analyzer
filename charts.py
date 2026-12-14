"""
Part 7 - Matplotlib charts
"""
import matplotlib
matplotlib.use("Agg")                 # save images without opening a window
import matplotlib.pyplot as plt

SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]
GRADE_ORDER = ["A+", "A", "B", "C", "D", "E", "F"]
BLUE, GREEN, ORANGE, RED = "#3b6fb6", "#3fa37c", "#e08a2e", "#d1495b"


def draw_dashboard_panels(axes, df):
    """Draw the six charts onto a 2x3 grid of axes (reused by the report)."""
    ax = axes.flatten()

    # 1. Bar - average by department
    dept = df.groupby("Department")["Average"].mean().sort_values(ascending=False)
    bars = ax[0].bar(dept.index, dept.values, color=BLUE)
    ax[0].bar_label(bars, fmt="%.1f", fontsize=8)
    ax[0].set_title("Average Marks by Department"); ax[0].set_ylabel("Average")
    ax[0].tick_params(axis="x", rotation=20)

    # 2. Histogram - distribution of Average
    ax[1].hist(df["Average"], bins=20, color=GREEN, edgecolor="white")
    ax[1].axvline(df["Average"].mean(), color=RED, linestyle="--", label="Mean")
    ax[1].set_title("Distribution of Average Marks"); ax[1].set_xlabel("Average"); ax[1].legend()

    # 3. Scatter - study hours vs average
    ax[2].scatter(df["Study_Hours_Per_Week"], df["Average"], alpha=0.5, s=14, color=ORANGE)
    ax[2].set_title("Study Hours vs Average"); ax[2].set_xlabel("Study hours / week")
    ax[2].set_ylabel("Average")

    # 4. Box plot - marks by subject
    ax[3].boxplot([df[s] for s in SUBJECTS], tick_labels=SUBJECTS, patch_artist=True,
                  boxprops=dict(facecolor="#a9c4eb"), medianprops=dict(color=RED))
    ax[3].set_title("Marks by Subject"); ax[3].tick_params(axis="x", rotation=20)

    # 5. Pie - grade distribution
    counts = df["Grade"].value_counts().reindex(GRADE_ORDER).dropna()
    wedges, _, _ = ax[4].pie(counts.values, autopct=lambda p: f"{p:.0f}%" if p >= 4 else "",
                             startangle=90, textprops={"fontsize": 8}, pctdistance=0.75,
                             wedgeprops=dict(edgecolor="white"))
    ax[4].legend(wedges, [f"{g} ({int(n)})" for g, n in zip(counts.index, counts.values)],
                 loc="center left", bbox_to_anchor=(0.92, 0.5), fontsize=7, frameon=False)
    ax[4].set_title("Grade Distribution")

    # 6. Line - average by exam date
    daily = df.groupby("Exam_Date")["Average"].mean()
    ax[5].plot(daily.index, daily.values, marker="o", color=BLUE)
    ax[5].set_title("Average Marks by Exam Date"); ax[5].tick_params(axis="x", rotation=40)
    ax[5].set_ylabel("Average")
    for a in (ax[0], ax[1], ax[2], ax[3], ax[5]):
        a.grid(alpha=0.25)


def save_dashboard(df, path):
    fig, axes = plt.subplots(2, 3, figsize=(16, 9))
    fig.suptitle("Student Performance Dashboard", fontsize=18, fontweight="bold")
    draw_dashboard_panels(axes, df)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(path, dpi=130)
    plt.close(fig)
    print(f"[OK] Saved dashboard -> {path}")


def save_outlier_boxplots(df_before, path):
    """Box plots of the RAW data to show the outliers found by IQR."""
    cols = ["Study_Hours_Per_Week", "Statistics", "Attendance_Pct", "Math"]
    fig, axes = plt.subplots(1, len(cols), figsize=(12, 4))
    for a, c in zip(axes, cols):
        a.boxplot(df_before[c].dropna(), patch_artist=True, boxprops=dict(facecolor="#f4c7a1"))
        a.set_title(c, fontsize=10)
    fig.suptitle("Outlier detection (raw data, IQR rule)")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    print(f"[OK] Saved outlier box plots -> {path}")


def save_correlation_chart(df, path):
    cols = ["Study_Hours_Per_Week", "Attendance_Pct", "Average"]
    corr = df[cols].corr()
    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(3)); ax.set_xticklabels(["Study Hrs", "Attendance", "Average"])
    ax.set_yticks(range(3)); ax.set_yticklabels(["Study Hrs", "Attendance", "Average"])
    for i in range(3):
        for j in range(3):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center")
    fig.colorbar(im); ax.set_title("Correlation heatmap")
    fig.tight_layout(); fig.savefig(path, dpi=120); plt.close(fig)
    print(f"[OK] Saved correlation chart -> {path}")
