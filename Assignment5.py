# Program Name: Assignment5.py
# Course: IT3883
# Student Name: Tamia Jackson
# Assignment Number: Assignment 5
# Due Date: 04/22/2026
# Purpose: This program creates a SQLite database, reads temperature data, stores it in a table, and
# calculates the average temperature for Sunday and Thursday.
# Resources Used: class notes and python documentation.

import sqlite3

# database connection

connection = sqlite3.connect("temperature.db")
cursor = connection.cursor()

# table

cursor.execute("""
CREATE TABLE IF NOT EXISTS Temperature_Readings (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Day_Of_Week TEXT,
    Temperature_Value REAL
)
""")

# read file and insert data

file = open("Assignment5input.txt", "r")

for line in file:
    data = line.strip().split()

    day = data[0]
    temperature = float(data[1])

    cursor.execute(
        "INSERT INTO Temperature_Readings (Day_Of_Week, Temperature_Value) VALUES (?, ?)",
        (day, temperature)
    )

file.close()

# inserts
connection.commit()


# averages

cursor.execute("""
SELECT AVG(Temperature_Value)
FROM Temperature_Readings
WHERE Day_Of_Week = 'Sunday'
""")

sunday_avg = cursor.fetchone()[0]

cursor.execute("""
SELECT AVG(Temperature_Value)
FROM Temperature_Readings
WHERE Day_Of_Week = 'Thursday'
""")

thursday_avg = cursor.fetchone()[0]


# results

print("Average Sunday Temperature:", round(sunday_avg, 2))
print("Average Thursday Temperature:", round(thursday_avg, 2))


# close database

connection.close()