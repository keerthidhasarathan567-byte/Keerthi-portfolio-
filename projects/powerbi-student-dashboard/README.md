# Student Performance Dashboard (Power BI)

An interactive Power BI dashboard that analyses student marks, attendance, and study
habits across departments, semesters, and subjects — built by **Keerthika D**,
B.Tech Artificial Intelligence & Data Science student (2025–2029) and aspiring
Data Engineer.

## Tech used

- **Power BI Desktop** — dashboard and visuals
- **DAX** — KPI measures (see [`dax_measures.md`](dax_measures.md))
- **Data analysis** — exploring patterns between attendance, study hours, and marks

## Dataset

[`student_performance.csv`](student_performance.csv) — **300 rows: 60 students × 5 subjects**.

| Column | Description |
| --- | --- |
| `StudentID` | Unique student ID (STU001–STU060) |
| `Name` | Student name |
| `Department` | AI & Data Science, Computer Science, Electronics & Communication, Electrical & Electronics, Information Technology |
| `Semester` | 3, 4, or 5 |
| `Subject` | Mathematics, Python Programming, DBMS, Data Structures, Machine Learning |
| `Marks` | Marks scored out of 100 |
| `AttendancePercent` | Attendance percentage |
| `StudyHoursPerDay` | Average self-study hours per day |

## How to build the dashboard in Power BI Desktop

1. **Import the data** — Home → Get Data → Text/CSV → select `student_performance.csv` → Load.
2. **Create the measures** — Modeling → New measure, and paste each DAX measure from
   [`dax_measures.md`](dax_measures.md) (Total Students, Average Marks, Pass Percentage,
   Topper Marks, Average Attendance, High Performers, At Risk Students).
   Format *Pass Percentage* as a percentage.
3. **KPI cards** — add Card visuals for Total Students, Average Marks, Pass Percentage,
   Topper Marks, and Average Attendance across the top of the page.
4. **Bar chart — Average Marks by Department** — clustered bar chart with
   `Department` on the axis and the *Average Marks* measure as the value.
5. **Column chart — Marks by Subject** — clustered column chart with `Subject` on the
   axis and *Average Marks* as the value.
6. **Scatter chart — Attendance vs Marks** — `AttendancePercent` on the X axis,
   `Marks` on the Y axis, one point per record; optionally add `StudyHoursPerDay`
   as the point size.
7. **Slicers** — add slicers for `Department` and `Semester` so the whole dashboard
   can be filtered interactively.
8. **Finish** — add a title textbox ("Student Performance Dashboard"), apply a clean
   theme, and save as `Student_Performance_Dashboard.pbix`.

## Key insights (from this dataset)

- **60 students, 300 subject results** — overall average marks **69.2 / 100** and a
  **pass percentage of 95.3%** (pass mark 40).
- **Top score is 99**, and the top student overall averages **96.2** across all
  five subjects (AI & Data Science department).
- **61 results (about 20%) are high performers** scoring 85+, while **14 results
  are at risk** (below 40) and would need academic support.
- **Electronics & Communication (75.4)** and **AI & Data Science (74.3)** lead the
  department averages; **Information Technology (62.4)** trails — a gap of about
  13 marks between the highest and lowest departments.
- **Mathematics is the toughest subject** (average 64.5), while **Machine Learning
  (72.2)** and **Python Programming (71.2)** score highest.
- **Study hours matter**: students who study more hours per day tend to score higher
  marks (positive correlation ≈ 0.33). Average attendance is **82.9%**.
- Semester 3 students average slightly higher (71.6) than Semester 4 (67.7) and
  Semester 5 (68.4) in this sample.

## What this project shows

Data cleaning and modelling in Power BI, writing DAX measures, designing an
interactive dashboard with cards, charts, scatter plots, and slicers, and turning
raw student data into clear, presentable insights.
