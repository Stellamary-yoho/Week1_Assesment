#!/usr/bin/env python
# coding: utf-8

# # Task 1: Python Core, OOP and Errors
# 
# ## Objective
# To learn Python basics, functions, classes and error handling.

# 

# In[18]:


# TASK 1: PYTHON CORE, OOP AND ERRORS

import pandas as pd

# Employee Data
employees = [
    {"id": 1, "name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
    {"id": 2, "name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
    {"id": 3, "name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
    {"id": 4, "name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
    {"id": 5, "name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
    {"id": 6, "name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
    {"id": 7, "name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
    {"id": 8, "name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"}
]

# 1. Function using *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=7000))


# 2. Employee Class
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


# 3. Manager Class using Inheritance
class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"


employee1 = Employee("Arun", 30000)
manager1 = Manager("Priya", 60000, 5)

print("\nEmployee Details:", employee1.get_details())
print("Annual Salary:", employee1.annual_salary())

print("\nManager Details:", manager1.get_details())


# 4. Custom Exception
class InvalidSalaryError(Exception):
    pass


try:
    employee2 = Employee("Test", -500)

    if employee2.salary < 0:
        raise InvalidSalaryError("Invalid salary: -500")

except InvalidSalaryError as e:
    print("\nError:", e)

finally:
    print("Transaction finished")


# 5. List Comprehension - Salary Above 50000
high_salary_names = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("\nAbove 50000:", high_salary_names)


# 6. Map and Lambda - Add 10% Raise
updated_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)

print("\nUpdated Salaries:", updated_salaries)


# 7. Filter - Chennai Employees
chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

print("\nChennai:", [emp["name"] for emp in chennai_employees])


# 8. For Loop with Continue and Break
print("\nLoop Output:")

salaries = [30000, 0, 45000, 60000, 90000, 52000]

for salary in salaries:

    if salary == 0:
        continue

    if salary > 85000:
        break

    print(salary)


# In[ ]:





# # Task 2: Files, APIs and Environment
# 
# ## Objective
# To learn file handling and API operations.

# In[24]:


# TASK 2: FILES, APIs AND ENVIRONMENT

import csv
import json
import requests
import os
from dotenv import load_dotenv

# 1. Read employees.csv using DictReader
with open("../data/employees.csv", "r", newline="") as file:

    reader = csv.DictReader(file)
    employees = list(reader)

print("Rows read:", len(employees))


# 2. Write employees.json
with open("../data/employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("employees.json created successfully")


# 3. Create high_earners.csv
high_earners = []

for emp in employees:
    if float(emp["salary"]) > 50000:
        high_earners.append(emp)

with open("../data/high_earners.csv", "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=employees[0].keys())

    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


# 4. Load API_KEY from .env
load_dotenv()

api_key = os.getenv("API_KEY")

print("\nAPI Key Loaded:", api_key is not None)


# 5. GET API Request
url = "https://jsonplaceholder.typicode.com/users"

try:

    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 Users:")

    for user in users[:3]:
        print(user["id"], "-", user["name"], "-", user["email"])

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to API")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)


# 6. Check 404 Error
try:

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("\n/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")


# 7. Parse Nested JSON using get()
try:

    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    user_details = []

    for user in users:

        address = user.get("address", {})
        geo = address.get("geo", {})

        user_details.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "city": address.get("city"),
            "latitude": geo.get("lat"),
            "longitude": geo.get("lng")
        })

    with open("../data/users.json", "w") as file:
        json.dump(user_details, file, indent=4)

    print("\nusers.json created successfully")

except requests.exceptions.RequestException as e:
    print("API Error:", e)


# # Task 3: NumPy, Pandas and Matplotlib
# 
# ## Objective
# To analyse employee data using Python libraries.

# In[25]:


# TASK 3: NUMPY, PANDAS AND MATPLOTLIB

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create required folders
os.makedirs("data", exist_ok=True)
os.makedirs("reports/figures", exist_ok=True)


# ------------------------------------------------
# 1. NUMPY - STUDENT MARKS
# ------------------------------------------------

marks = np.array([
    [85, 90, 78],
    [75, 80, 88],
    [92, 85, 95],
    [68, 72, 80]
])

print("\nStudent Marks:\n", marks)

print("\nShape:", marks.shape)

student_avg = np.mean(marks, axis=1)
print("\nStudent Averages:", student_avg)

subject_avg = np.mean(marks, axis=0)
print("\nSubject Averages:", subject_avg)

grace_marks = marks + 5
print("\nMarks After Grace Marks:\n", grace_marks)

weights = np.array([0.40, 0.30, 0.30])

weighted_scores = np.dot(grace_marks, weights)
print("\nWeighted Scores:", weighted_scores)


# ------------------------------------------------
# 2. CREATE EMPLOYEES CSV
# ------------------------------------------------

employees = pd.DataFrame({
    "id": [1, 2, 3, 4, 5, 6, 7, 8, 1],
    "name": [
        "Arun", "Priya", "Rahul", "Divya",
        "Karthik", "Meena", "Suresh", "Anitha", "Arun"
    ],
    "department": [
        "Sales", "HR", "IT", "IT",
        "Finance", "Sales", "IT", "HR", "Sales"
    ],
    "salary": [
        30000, 45000, np.nan, 75000,
        90000, 52000, 68000, np.nan, 30000
    ],
    "city": [
        "Chennai", "Chennai", "Bangalore", "Chennai",
        "Mumbai", "Bangalore", "Chennai", "Mumbai", "Chennai"
    ]
})

employees.to_csv("data/employees.csv", index=False)

print("\nEmployees CSV Created")
print(employees)


# ------------------------------------------------
# 3. LOAD AND EXPLORE EMPLOYEE DATA
# ------------------------------------------------

df = pd.read_csv("data/employees.csv")

print("\nEmployee Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

print("\nUsing LOC:")
print(df.loc[0:4, ["name", "department", "salary"]])

print("\nUsing ILOC:")
print(df.iloc[0:5, 0:3])

print("\nFiltering IT Employees:")
print(df[df["department"] == "IT"])

print("\nSalary Greater Than 50000:")
print(df[df["salary"] > 50000])


# ------------------------------------------------
# 4. CREATE DEPARTMENTS CSV
# ------------------------------------------------

departments = pd.DataFrame({
    "department": [
        "Sales", "HR", "IT", "Finance", "Marketing"
    ],
    "head": [
        "Ramesh", "Lakshmi", "Suresh", "Anitha", "Karthik"
    ],
    "budget": [
        500000, 300000, 800000, 600000, 400000
    ]
})

departments.to_csv("data/departments.csv", index=False)

print("\nDepartments CSV:")
print(departments)


# ------------------------------------------------
# 5. DATA CLEANING
# ------------------------------------------------

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing salaries using median
median_salary = df["salary"].median()

df["salary"] = df["salary"].fillna(median_salary)

# Remove duplicate records
df = df.drop_duplicates()

# Correct data types
df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(float)
df["name"] = df["name"].astype(str)
df["department"] = df["department"].astype(str)
df["city"] = df["city"].astype(str)

print("\nCleaned Employee Data:")
print(df)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nCorrected Data Types:")
print(df.dtypes)

df.to_csv("data/employees_cleaned.csv", index=False)


# ------------------------------------------------
# 6. GROUPBY AND AGGREGATION
# ------------------------------------------------

department_summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment Summary:")
print(department_summary)


# ------------------------------------------------
# 7. MERGE OPERATIONS
# ------------------------------------------------

dept_df = pd.read_csv("data/departments.csv")

# Inner Merge
inner_merge = pd.merge(
    df, dept_df, on="department", how="inner"
)

print("\nInner Merge:")
print(inner_merge)

# Left Merge
left_merge = pd.merge(
    df, dept_df, on="department", how="left"
)

print("\nLeft Merge:")
print(left_merge)

# Outer Merge
outer_merge = pd.merge(
    df, dept_df, on="department", how="outer"
)

print("\nOuter Merge:")
print(outer_merge)

# Department without employees
empty_departments = dept_df[
    ~dept_df["department"].isin(df["department"])
]

print("\nDepartments Without Employees:")
print(empty_departments)


# ------------------------------------------------
# 8. BAR CHART
# ------------------------------------------------

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

bars = plt.bar(
    avg_salary.index,
    avg_salary.values,
    label="Average Salary"
)

plt.title("Average Salary Per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.bar_label(bars, fmt="%.0f")

plt.tight_layout()
plt.savefig("reports/figures/bar_chart.png")
plt.show()

print("Insight: The bar chart compares average salaries across departments.")


# ------------------------------------------------
# 9. HISTOGRAM
# ------------------------------------------------

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    edgecolor="black",
    label="Employee Salary"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()

plt.tight_layout()
plt.savefig("reports/figures/histogram.png")
plt.show()

print("Insight: The histogram displays the distribution of employee salaries.")


# ------------------------------------------------
# 10. SCATTER PLOT
# ------------------------------------------------

plt.figure(figsize=(8, 5))

for department in df["department"].unique():

    dept_data = df[df["department"] == department]

    plt.scatter(
        dept_data["id"],
        dept_data["salary"],
        label=department
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.tight_layout()
plt.savefig("reports/figures/scatter_plot.png")
plt.show()

print("Insight: The scatter plot compares individual employee salaries by department.")


# ------------------------------------------------
# 11. LINE CHART
# ------------------------------------------------

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

monthly_sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    monthly_sales,
    marker="o",
    label="Monthly Sales"
)

plt.title("Monthly Sales Report")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()

plt.tight_layout()
plt.savefig("reports/figures/line_chart.png")
plt.show()

print("Insight: Monthly sales increased overall from January to June.")


# ------------------------------------------------
# 12. FINAL OUTPUT
# ------------------------------------------------

print("\nTASK 3 COMPLETED SUCCESSFULLY")

print("Created Files:")
print("1. employees.csv")
print("2. departments.csv")
print("3. employees_cleaned.csv")
print("4. bar_chart.png")
print("5. histogram.png")
print("6. scatter_plot.png")
print("7. line_chart.png")


# 

# # Week 1 Assessment
# 
# ## Task 1: Python Core, OOP and Errors
# 
# ## Task 2: Files, APIs and Environment
# 
# ## Task 3: NumPy, Pandas and Matplotlib
# 
# ## Task 4: Git, Terminal and Notebook

# In[26]:


# Measure execution time

import numpy as np

numbers = np.arange(1000)

get_ipython().run_line_magic('timeit', 'np.sum(numbers)')


# In[ ]:




