"""
Part 1 - Python core
--------------------
* 5 sample records (list of dictionaries), tuples, sets
* string methods, comprehensions
* menu-driven program (lookup by ID, toppers, count by department)
"""
import csv
import os

SAMPLE_RECORDS = [
    {"id": "S1001", "name": "  divya murugan ", "dept": "CS",         "marks": [70, 63, 75, 75, 79]},
    {"id": "S1002", "name": "MEENA nathan",     "dept": "ECE",        "marks": [63, 55, 52, 54, 75]},
    {"id": "S1003", "name": "rahul  selvam",    "dept": "CS",         "marks": [66, 72, 48, 58, 81]},
    {"id": "S1004", "name": " suresh pillai",   "dept": "IT",         "marks": [67, 44, 43, 55, 63]},
    {"id": "S1005", "name": "janani krishnan ", "dept": "Commerce",   "marks": [88, 91, 85, 90, 94]},
]


def basics_demo():
    print("=== Part 1: Python core demo ===")

    # tuples and sets
    subjects = ("Math", "Python", "Statistics", "DBMS", "English")      # tuple: fixed
    departments = {r["dept"] for r in SAMPLE_RECORDS}                    # set: unique
    print("Subjects (tuple):", subjects, "| first:", subjects[0])
    print("Departments (set):", departments)

    # string methods
    print("\nString methods on names:")
    for r in SAMPLE_RECORDS:
        clean = r["name"].strip().title()
        first, last = clean.split()[0], clean.split()[-1]
        print(f"  '{r['name']}' -> '{clean}' | first={first} last={last} initials={first[0]}{last[0]}")

    # comprehensions
    totals = {r["id"]: sum(r["marks"]) for r in SAMPLE_RECORDS}                      # dict
    high_math = [r["name"].strip().title() for r in SAMPLE_RECORDS if r["marks"][0] > 75]  # list
    unique_depts = {r["dept"] for r in SAMPLE_RECORDS}                               # set
    above_75 = [m for r in SAMPLE_RECORDS for m in r["marks"] if m > 75]             # list
    print("\n{ID: total}      :", totals)
    print("Math > 75         :", high_math)
    print("Unique departments:", unique_depts)
    print("All marks > 75    :", above_75)


def load_students_from_csv(path):
    """Read the cleaned CSV into a list of dictionaries (csv module)."""
    students = []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                row["Average"] = float(row["Average"])
                students.append(row)
    except FileNotFoundError:
        print("Cleaned file not found - using the 5 sample records instead.")
        for r in SAMPLE_RECORDS:
            students.append({"Student_ID": r["id"], "Name": r["name"].strip().title(),
                             "Department": r["dept"], "Average": sum(r["marks"]) / 5,
                             "Grade": "-", "Result": "-"})
    return students


def menu(students):
    """Menu-driven program: while loop + if/elif/else + break/continue."""
    while True:
        print("\n------ Student Performance Menu ------")
        print("1. Lookup student by ID")
        print("2. Show toppers")
        print("3. Count students by department")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            sid = input("Enter Student ID (e.g. S1017): ").strip().upper()
            if sid == "":
                print("ID cannot be empty.")
                continue                                   # go back to the menu
            found = [s for s in students if s["Student_ID"] == sid]
            if found:
                s = found[0]
                print(f"{s['Student_ID']} | {s['Name']} | {s['Department']} | "
                      f"Average {s['Average']:.2f} | Grade {s['Grade']} | {s['Result']}")
            else:
                print("No student found with that ID.")
        elif choice == "2":
            try:
                n = int(input("How many toppers? "))
            except ValueError:
                print("Please enter a number.")
                continue
            if n <= 0:
                print("Number of toppers must be greater than zero.")
                continue
            ranked = sorted(students, key=lambda s: s["Average"], reverse=True)[:n]
            for rank, s in enumerate(ranked, start=1):
                print(f"{rank}. {s['Name']:<20} {s['Department']:<10} {s['Average']:.2f}")
        elif choice == "3":
            counts = {}
            for s in students:
                counts[s["Department"]] = counts.get(s["Department"], 0) + 1
            for dept, c in counts.items():
                print(f"{dept:<12}: {c}")
        elif choice == "4":
            print("Goodbye!")
            break                                          # leave the loop
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    basics_demo()
    path = os.path.join(os.path.dirname(__file__), "output", "cleaned_students.csv")
    menu(load_students_from_csv(path))
