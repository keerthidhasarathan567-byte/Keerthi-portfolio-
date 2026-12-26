-- ============================================================
-- Student Marks Analyzer - MySQL schema
-- Project by Keerthika D (B.Tech AI & Data Science, 2025-2029)
--
-- Run with:  mysql -u root -p < schema.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS student_marks_db;
USE student_marks_db;

CREATE TABLE IF NOT EXISTS student_marks (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    student_name     VARCHAR(100) NOT NULL,
    maths            INT NOT NULL,
    physics          INT NOT NULL,
    chemistry        INT NOT NULL,
    computer_science INT NOT NULL,
    english          INT NOT NULL
);

-- Sample data: marks out of 100 per subject
INSERT INTO student_marks
    (student_name, maths, physics, chemistry, computer_science, english)
VALUES
    ('Anitha R',   92, 88, 85, 95, 90),
    ('Bharath K',  78, 72, 80, 84, 76),
    ('Divya S',    95, 91, 89, 97, 93),
    ('Ezhil M',    64, 58, 62, 70, 66),
    ('Farhana A',  88, 84, 90, 92, 87),
    ('Gokul V',    45, 52, 48, 55, 50),
    ('Harini P',   81, 79, 83, 86, 82),
    ('Irfan N',    38, 44, 41, 47, 52),
    ('Janani T',   90, 87, 84, 91, 89),
    ('Karthik J',  73, 69, 75, 78, 71);

-- ============================================================
-- Analysis queries
-- ============================================================

-- 1) Average marks per subject
SELECT
    ROUND(AVG(maths), 2)            AS avg_maths,
    ROUND(AVG(physics), 2)          AS avg_physics,
    ROUND(AVG(chemistry), 2)        AS avg_chemistry,
    ROUND(AVG(computer_science), 2) AS avg_computer_science,
    ROUND(AVG(english), 2)          AS avg_english
FROM student_marks;

-- 2) Class topper (highest total)
SELECT
    student_name,
    (maths + physics + chemistry + computer_science + english) AS total,
    ROUND((maths + physics + chemistry + computer_science + english) / 5, 1)
        AS percentage
FROM student_marks
ORDER BY total DESC
LIMIT 1;

-- 3) Pass percentage (pass = 40+ in every subject)
SELECT
    COUNT(*) AS total_students,
    SUM(maths >= 40 AND physics >= 40 AND chemistry >= 40
        AND computer_science >= 40 AND english >= 40) AS passed,
    ROUND(
        SUM(maths >= 40 AND physics >= 40 AND chemistry >= 40
            AND computer_science >= 40 AND english >= 40)
        / COUNT(*) * 100, 1
    ) AS pass_percentage
FROM student_marks;

-- 4) Grade distribution
SELECT
    CASE
        WHEN maths < 40 OR physics < 40 OR chemistry < 40
             OR computer_science < 40 OR english < 40 THEN 'F'
        WHEN (maths + physics + chemistry + computer_science + english) / 5 >= 90 THEN 'A'
        WHEN (maths + physics + chemistry + computer_science + english) / 5 >= 75 THEN 'B'
        WHEN (maths + physics + chemistry + computer_science + english) / 5 >= 60 THEN 'C'
        ELSE 'D'
    END AS grade,
    COUNT(*) AS students
FROM student_marks
GROUP BY grade
ORDER BY grade;

-- 5) Full ranking with total, percentage and result
SELECT
    student_name,
    (maths + physics + chemistry + computer_science + english) AS total,
    ROUND((maths + physics + chemistry + computer_science + english) / 5, 1)
        AS percentage,
    CASE
        WHEN maths >= 40 AND physics >= 40 AND chemistry >= 40
             AND computer_science >= 40 AND english >= 40
        THEN 'Pass' ELSE 'Fail'
    END AS result
FROM student_marks
ORDER BY total DESC;
