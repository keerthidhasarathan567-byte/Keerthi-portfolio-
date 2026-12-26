# DAX Measures — Student Performance Dashboard

Table name assumed: `student_performance` (the name Power BI gives the imported CSV).
In Power BI Desktop: **Modeling → New measure**, paste each measure one at a time.

## 1. Total Students
Counts unique students (each student has one row per subject, so a distinct count is needed).

```dax
Total Students = DISTINCTCOUNT ( student_performance[StudentID] )
```

## 2. Average Marks
Overall average score across all subjects.

```dax
Average Marks = AVERAGE ( student_performance[Marks] )
```

## 3. Pass Percentage
Share of subject results with marks >= 40 (pass mark). Format the measure as a percentage.

```dax
Pass Percentage =
DIVIDE (
    CALCULATE ( COUNTROWS ( student_performance ), student_performance[Marks] >= 40 ),
    COUNTROWS ( student_performance )
)
```

## 4. Topper Marks
The highest single-subject score in the dataset.

```dax
Topper Marks = MAX ( student_performance[Marks] )
```

## 5. Average Attendance
Average attendance percentage across all records.

```dax
Average Attendance = AVERAGE ( student_performance[AttendancePercent] )
```

## 6. High Performers
Number of subject results scoring 85 or above.

```dax
High Performers =
CALCULATE ( COUNTROWS ( student_performance ), student_performance[Marks] >= 85 )
```

## 7. At Risk Students
Number of subject results below the pass mark (marks < 40) — these need attention/support.

```dax
At Risk Students =
CALCULATE ( COUNTROWS ( student_performance ), student_performance[Marks] < 40 )
```

## Bonus measures

Average study hours per day:

```dax
Average Study Hours = AVERAGE ( student_performance[StudyHoursPerDay] )
```

Fail percentage (complement of pass percentage):

```dax
Fail Percentage = 1 - [Pass Percentage]
```
