"""
Part 2 - Functions and OOP
--------------------------
* calculate_grade()  -> default + keyword arguments
* average()          -> *args
* lambda with map() and filter()
* Student / TopperStudent classes (private _marks, polymorphism)
"""

SUBJECTS = ["Math", "Python", "Statistics", "DBMS", "English"]


def calculate_grade(marks, pass_mark=40):
    """Return a letter grade for the given marks.

    pass_mark has a default value (40) but can be passed as a keyword:
        calculate_grade(72)                 -> 'B'
        calculate_grade(45, pass_mark=50)   -> 'F'
    """
    if marks < pass_mark:
        return "F"
    elif marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "E"


def average(*marks):
    """Average of any number of marks (uses *args)."""
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)


class Student:
    """A student with a private marks dictionary."""

    def __init__(self, student_id, name, marks, department="Unknown"):
        self.student_id = student_id
        self.name = name.strip().title()
        self.department = department
        self._marks = marks              # private by convention (leading underscore)

    # --- getters ---------------------------------------------------------
    def get_marks(self):
        return dict(self._marks)         # return a copy so outside code cannot change it

    def get_total(self):
        return sum(self._marks.values())

    def get_average(self):
        return average(*self._marks.values())

    def get_grade(self):
        return calculate_grade(self.get_average())

    def get_remark(self):
        """Overridden in TopperStudent (polymorphism)."""
        if self.get_average() < 40:
            return "At risk - needs support"
        return "Keep working"

    def __str__(self):
        return (f"{self.student_id:<6} {self.name:<20} {self.department:<10} "
                f"Avg={self.get_average():5.1f} Grade={self.get_grade():<2} -> {self.get_remark()}")


class TopperStudent(Student):
    """Inherits Student and overrides get_remark()."""

    def get_remark(self):
        return "Excellent! Topper"


def build_student_objects(df, topper_cutoff=75):
    """Turn dataframe rows into Student / TopperStudent objects."""
    students = []
    for _, row in df.iterrows():
        marks = {s: row[s] for s in SUBJECTS}
        avg = average(*marks.values())
        cls = TopperStudent if avg >= topper_cutoff else Student
        students.append(cls(row["Student_ID"], row["Name"], marks, row["Department"]))
    return students


def demo():
    print("=== Part 2: Functions and OOP demo ===")
    print("calculate_grade(72)                ->", calculate_grade(72))
    print("calculate_grade(45, pass_mark=50)  ->", calculate_grade(45, pass_mark=50))
    print("calculate_grade(marks=91)          ->", calculate_grade(marks=91))
    print("average(70, 80, 90)                ->", average(70, 80, 90))

    marks = [35, 48, 62, 77, 91]
    print("\nlambda + map  : add 5 grace marks ->", list(map(lambda m: min(m + 5, 100), marks)))
    print("lambda + filter: marks >= 40      ->", list(filter(lambda m: m >= 40, marks)))

    s1 = Student("S1", "  asha  raman ", {"Math": 55, "Python": 60, "Statistics": 48, "DBMS": 52, "English": 70}, "CS")
    s2 = TopperStudent("S2", "ravi kumar", {"Math": 90, "Python": 95, "Statistics": 88, "DBMS": 92, "English": 85}, "IT")
    print("\nPolymorphism - same method, different behaviour:")
    for s in (s1, s2):
        print("  ", s)


if __name__ == "__main__":
    demo()
