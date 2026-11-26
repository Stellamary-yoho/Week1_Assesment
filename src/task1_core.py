
import csv

# 1. Bonus function using *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 500, 1000, cap=6000))


# 2. Custom exception
class InvalidSalaryError(Exception):
    pass


# 3. Employee class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


# 4. Manager class using inheritance
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


employee = Employee("Arun", 30000)
manager = Manager("Priya", 50000, 5)

print("\nEmployee Details:")
print(employee.get_details())
print("Annual Salary:", employee.annual_salary())

print("\nManager Details:")
print(manager.get_details())


# 5. Custom exception handling
try:
    invalid_employee = Employee("Test", -500)

except InvalidSalaryError as error:
    print("\nError:", error)

finally:
    print("Transaction finished")


# 6. Read employee data from CSV
with open("data/employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

# Convert salary into integer
for emp in employees:
    emp["salary"] = int(emp["salary"])


# 7. List comprehension: Salary above 50000
high_salary_names = [
    emp["name"]
    for emp in employees
    if emp["salary"] > 50000
]

print("\nAbove 50000:", high_salary_names)


# 8. Map and lambda: Add 10% salary raise
updated_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)

print("\nSalary after 10% raise:", updated_salaries)


# 9. Filter: Chennai employees
chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)

chennai_names = [
    emp["name"] for emp in chennai_employees
]

print("\nChennai:", chennai_names)


# 10. For loop with continue and break
print("\nLoop demonstration:")

salaries = [30000, 0, 45000, 60000, 90000, 52000]

for salary in salaries:

    if salary == 0:
        continue

    if salary > 85000:
        print("Salary above 85000:", salary)
        break

    print("Salary:", salary)
