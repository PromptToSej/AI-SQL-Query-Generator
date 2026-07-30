import mysql.connector
from faker import Faker
import random

fake = Faker()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS company_db")
cursor.execute("USE company_db")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employee(
    EmployeeID INT PRIMARY KEY,
    Name VARCHAR(100),
    Department VARCHAR(50),
    Salary INT,
    Age INT,
    City VARCHAR(50)
)
""")

departments = [
    "IT",
    "HR",
    "Finance",
    "Sales",
    "Marketing",
    "Operations"
]

for i in range(1, 501):
    name = fake.name()
    dept = random.choice(departments)
    salary = random.randint(20000, 150000)
    age = random.randint(21, 60)
    city = fake.city()

    cursor.execute("""
    INSERT INTO Employee
    VALUES(%s,%s,%s,%s,%s,%s)
    """, (
        i,
        name,
        dept,
        salary,
        age,
        city
    ))

conn.commit()
conn.close()

print("500 records inserted successfully.")