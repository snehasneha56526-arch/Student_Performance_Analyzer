# Student Performance Analyzer

Beginner-level capstone project (Python, NumPy, Pandas, Matplotlib). No machine learning.

## How to run
```bash
pip install -r requirements.txt
python main.py          # runs Parts 1-7 and creates everything in output/
python main.py menu     # interactive menu (Part 1)
```

## Project structure
| File | Covers |
|---|---|
| `part1_python_core.py` | Part 1 - list of dicts, tuples, sets, string methods, comprehensions, menu program |
| `functions_oop.py` | Part 2 - `calculate_grade`, `average(*marks)`, lambda/map/filter, `Student` / `TopperStudent` |
| `loader.py` | Part 3 - CSV reading with try/except/else/finally, cleaning, CSV + JSON export |
| `analysis.py` | Parts 4-6 - NumPy demo, Pandas columns/groupby/merge, EDA, statistics, insights |
| `charts.py` | Part 7 - 2x3 dashboard, outlier box plots, correlation heatmap |
| `make_report.py` | One-page report as an image |
| `main.py` | Runs everything in order |

## Outputs (`output/`)
`cleaned_students.csv`, `summary.json`, `dashboard.png`, `project_report.png` (one-page report),
`outlier_boxplots.png`, `correlation_heatmap.png`, `at_risk_students.csv`

## Cleaning decisions
| Issue | Fix |
|---|---|
| 10 duplicate rows | `drop_duplicates()` |
| Gender: `male`, `FEMALE`, missing | strip + `title()`; missing -> `Unknown` |
| Missing marks / attendance / study hours | filled with column median |
| Missing Parental_Education | `Unknown` |
| Extracurricular "None" | kept as a real category (pandas would read it as NaN, so `keep_default_na=False`) |
| Study hours < 0 or > 60 | treated as invalid, replaced by median |
| Statistics marks < 10 (0, 2) | treated as entry errors, replaced by median |
| Exam_Date text (dd-mm-yyyy) | `pd.to_datetime(format="%d-%m-%Y")` |

## Definitions
* **Grade** (from Average): A+ >=90, A >=80, B >=70, C >=60, D >=50, E >=40, F <40
* **Result**: Pass only if the student scored >= 40 in every subject
* **At-risk**: Average < 40 OR Attendance < 65%
