# Student Marks Analyzer (Python + MySQL)

A data-analysis project by **Keerthika D**, B.Tech Artificial Intelligence
and Data Science student (2025–2029) at Arunachala College of Engineering
for Women, Kanyakumari, and aspiring Data Engineer.

The program stores a class's subject marks in MySQL and prints an analysis
report: average marks per subject, the class topper, pass percentage, grade
distribution, and a full student ranking.

## Tech used

- **Python** — analysis logic and report printing
- **MySQL** — storing student marks (`mysql-connector-python` driver)
- **SQL** — schema, sample data, and analysis queries in `schema.sql`

## Files

| File                | Description                                             |
| ------------------- | ------------------------------------------------------- |
| `marks_analyzer.py` | Main program: MySQL connection + analysis report        |
| `schema.sql`        | CREATE DATABASE/TABLE, sample INSERTs, analysis queries |
| `README.md`         | This file                                               |

## How to run

### Quick demo (no MySQL needed)

```bash
python3 marks_analyzer.py
```

If MySQL or the connector package is not available, the program
automatically runs in **demo mode** and performs the same analysis on
in-memory sample data, so it always prints a report.

### With a real MySQL server

```bash
pip install mysql-connector-python
MYSQL_USER=root MYSQL_PASSWORD=yourpassword python3 marks_analyzer.py
```

Credentials are read from environment variables — nothing is hard-coded:

| Variable         | Default           |
| ---------------- | ----------------- |
| `MYSQL_HOST`     | `localhost`       |
| `MYSQL_PORT`     | `3306`            |
| `MYSQL_USER`     | `root`            |
| `MYSQL_PASSWORD` | *(empty)*         |
| `MYSQL_DATABASE` | `student_marks_db`|

On the first run the program creates the database and the `student_marks`
table and inserts sample data for 10 students. Re-running it reuses the
existing data without duplicating rows.

You can also set up the database manually and try the analysis queries:

```bash
mysql -u root -p < schema.sql
```

## What the analysis shows

- **Average marks per subject** — Maths, Physics, Chemistry,
  Computer Science, English (each out of 100), with a text bar chart
- **Class topper** — student with the highest total out of 500
- **Pass percentage** — pass means 40+ marks in every subject
- **Grade distribution** — A (90%+), B (75%+), C (60%+), D (40%+), F (fail)
- **Student ranking** — every student ranked by total marks

## Sample output

```text
Student Marks Analyzer (Python + MySQL)
MySQL not available (ModuleNotFoundError).
Running in DEMO MODE with in-memory sample data instead.

==========================================================
            STUDENT MARKS ANALYSIS REPORT
==========================================================
Total students : 10
Subjects       : Maths, Physics, Chemistry, Computer Science, English (each out of 100)

--- Average marks per subject ---
Maths               74.40  #####################################
Physics             72.40  ####################################
Chemistry           73.70  ####################################
Computer Science    79.50  #######################################
English             75.60  #####################################

--- Class topper ---
Divya S with 465/500 (93.0%)

--- Pass percentage ---
9 of 10 students passed (90.0%)  [pass = 40+ in every subject]

--- Grade distribution ---
Grade A:  2 student(s)  ##
Grade B:  4 student(s)  ####
Grade C:  2 student(s)  ##
Grade D:  1 student(s)  #
Grade F:  1 student(s)  #

--- Student ranking ---
Rank Name          Total   Percent   Grade  Result
1    Divya S       465     93.0      A      Pass
2    Anitha R      450     90.0      A      Pass
3    Farhana A     441     88.2      B      Pass
4    Janani T      441     88.2      B      Pass
5    Harini P      411     82.2      B      Pass
6    Bharath K     390     78.0      B      Pass
7    Karthik J     366     73.2      C      Pass
8    Ezhil M       320     64.0      C      Pass
9    Gokul V       250     50.0      D      Pass
10   Irfan N       222     44.4      F      Fail
==========================================================
```

## Connect

- GitHub: https://github.com/keerthidhasarathan567-byte
- LinkedIn: https://www.linkedin.com/in/keerthika-d-209a0837a
- Portfolio: https://keerthika-portfolio-psi.vercel.app
- Email: keerthidhasarathan567@gmail.com
