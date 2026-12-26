#!/usr/bin/env python3
"""
Student Marks Analyzer (Python + MySQL)
========================================

A small data-analysis project by Keerthika D, B.Tech Artificial
Intelligence and Data Science student (2025-2029) and aspiring
Data Engineer.

What it does
------------
1. Connects to a MySQL server using mysql-connector-python.
   Credentials are read from environment variables (with sensible
   local defaults), so no password is hard-coded in the source:

       MYSQL_HOST      (default: localhost)
       MYSQL_PORT      (default: 3306)
       MYSQL_USER      (default: root)
       MYSQL_PASSWORD  (default: empty)
       MYSQL_DATABASE  (default: student_marks_db)

2. Creates the database and the `student_marks` table if they do
   not already exist.
3. Inserts sample marks for a class of students (only when the
   table is empty, so re-running the script never duplicates data).
4. Prints an analysis report:
       - average marks per subject
       - class topper (highest total)
       - pass percentage (students with >= 40 in every subject)
       - grade distribution (A / B / C / D / F based on percentage)

Fallback demo mode
------------------
If MySQL is not installed, not running, or the connector package is
missing, the program automatically switches to demo mode and runs
the exact same analysis on in-memory sample data. That means

    python3 marks_analyzer.py

always works and prints results, with or without a MySQL server.

To use real MySQL:
    pip install mysql-connector-python
    MYSQL_USER=root MYSQL_PASSWORD=yourpassword python3 marks_analyzer.py
"""

import os
import sys
from collections import Counter

# ----------------------------------------------------------------------
# Sample data: (student_name, maths, physics, chemistry, computer_science, english)
# Marks are out of 100 per subject.
# ----------------------------------------------------------------------
SAMPLE_MARKS = [
    ("Anitha R",   92, 88, 85, 95, 90),
    ("Bharath K",  78, 72, 80, 84, 76),
    ("Divya S",    95, 91, 89, 97, 93),
    ("Ezhil M",    64, 58, 62, 70, 66),
    ("Farhana A",  88, 84, 90, 92, 87),
    ("Gokul V",    45, 52, 48, 55, 50),
    ("Harini P",   81, 79, 83, 86, 82),
    ("Irfan N",    38, 44, 41, 47, 52),   # fails Maths (< 40)
    ("Janani T",   90, 87, 84, 91, 89),
    ("Karthik J",  73, 69, 75, 78, 71),
]

SUBJECTS = ["Maths", "Physics", "Chemistry", "Computer Science", "English"]
PASS_MARK = 40  # minimum marks needed in every subject to pass


# ----------------------------------------------------------------------
# MySQL setup
# ----------------------------------------------------------------------
def get_mysql_config():
    """Read MySQL credentials from environment variables."""
    return {
        "host": os.environ.get("MYSQL_HOST", "localhost"),
        "port": int(os.environ.get("MYSQL_PORT", "3306")),
        "user": os.environ.get("MYSQL_USER", "root"),
        "password": os.environ.get("MYSQL_PASSWORD", ""),
        "database": os.environ.get("MYSQL_DATABASE", "student_marks_db"),
    }


def fetch_marks_from_mysql():
    """
    Connect to MySQL, create the database/table if needed, insert the
    sample data when the table is empty, and return all rows as a list
    of tuples: (name, maths, physics, chemistry, computer_science, english).

    Raises an exception if MySQL or the connector is unavailable, so the
    caller can fall back to demo mode.
    """
    import mysql.connector  # imported here so demo mode needs no package

    config = get_mysql_config()
    database = config.pop("database")

    # Connect without selecting a database first, so we can create it.
    connection = mysql.connector.connect(**config)
    cursor = connection.cursor()

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{database}`")
    cursor.execute(f"USE `{database}`")
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS student_marks (
            id               INT AUTO_INCREMENT PRIMARY KEY,
            student_name     VARCHAR(100) NOT NULL,
            maths            INT NOT NULL,
            physics          INT NOT NULL,
            chemistry        INT NOT NULL,
            computer_science INT NOT NULL,
            english          INT NOT NULL
        )
        """
    )

    # Insert sample data only once (when the table is empty).
    cursor.execute("SELECT COUNT(*) FROM student_marks")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            """
            INSERT INTO student_marks
                (student_name, maths, physics, chemistry, computer_science, english)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            SAMPLE_MARKS,
        )
        connection.commit()
        print(f"Inserted {len(SAMPLE_MARKS)} sample students into MySQL.")

    cursor.execute(
        """
        SELECT student_name, maths, physics, chemistry, computer_science, english
        FROM student_marks
        ORDER BY student_name
        """
    )
    rows = cursor.fetchall()

    cursor.close()
    connection.close()
    return rows


# ----------------------------------------------------------------------
# Analysis (shared by MySQL mode and demo mode)
# ----------------------------------------------------------------------
def grade_for(percentage):
    """Convert an overall percentage to a letter grade."""
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def analyse(rows):
    """Print the analysis report for a list of student-mark rows."""
    if not rows:
        print("No student records found.")
        return

    total_students = len(rows)

    # Per-student totals and percentages.
    students = []
    for name, *marks in rows:
        total = sum(marks)
        percentage = total / len(marks)  # each subject is out of 100
        passed = all(mark >= PASS_MARK for mark in marks)
        students.append(
            {
                "name": name,
                "marks": marks,
                "total": total,
                "percentage": percentage,
                "passed": passed,
                "grade": grade_for(percentage) if passed else "F",
            }
        )

    print("\n" + "=" * 58)
    print("            STUDENT MARKS ANALYSIS REPORT")
    print("=" * 58)
    print(f"Total students : {total_students}")
    print(f"Subjects       : {', '.join(SUBJECTS)} (each out of 100)")

    # 1) Average marks per subject.
    print("\n--- Average marks per subject ---")
    for index, subject in enumerate(SUBJECTS):
        average = sum(s["marks"][index] for s in students) / total_students
        bar = "#" * int(average // 2)  # simple text bar chart
        print(f"{subject:<18} {average:6.2f}  {bar}")

    # 2) Class topper.
    topper = max(students, key=lambda s: s["total"])
    print("\n--- Class topper ---")
    print(
        f"{topper['name']} with {topper['total']}/500 "
        f"({topper['percentage']:.1f}%)"
    )

    # 3) Pass percentage.
    passed_count = sum(1 for s in students if s["passed"])
    pass_percentage = passed_count / total_students * 100
    print("\n--- Pass percentage ---")
    print(
        f"{passed_count} of {total_students} students passed "
        f"({pass_percentage:.1f}%)  [pass = {PASS_MARK}+ in every subject]"
    )

    # 4) Grade distribution.
    distribution = Counter(s["grade"] for s in students)
    print("\n--- Grade distribution ---")
    for grade in ["A", "B", "C", "D", "F"]:
        count = distribution.get(grade, 0)
        bar = "#" * count
        print(f"Grade {grade}: {count:>2} student(s)  {bar}")

    # 5) Full student table, ranked by total.
    print("\n--- Student ranking ---")
    print(f"{'Rank':<5}{'Name':<14}{'Total':<8}{'Percent':<10}{'Grade':<7}Result")
    ranked = sorted(students, key=lambda s: s["total"], reverse=True)
    for rank, student in enumerate(ranked, start=1):
        result = "Pass" if student["passed"] else "Fail"
        print(
            f"{rank:<5}{student['name']:<14}{student['total']:<8}"
            f"{student['percentage']:<10.1f}{student['grade']:<7}{result}"
        )
    print("=" * 58)


# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------
def main():
    print("Student Marks Analyzer (Python + MySQL)")
    try:
        rows = fetch_marks_from_mysql()
        print("Connected to MySQL successfully.")
    except Exception as error:  # connector missing / server down / bad login
        print(f"MySQL not available ({error.__class__.__name__}).")
        print("Running in DEMO MODE with in-memory sample data instead.")
        rows = SAMPLE_MARKS

    analyse(rows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
