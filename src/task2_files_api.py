
import csv
import json
import requests
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

api_key = os.getenv("API_KEY")
print("API key loaded:", bool(api_key))


# 1. Read employees.csv using DictReader
employees = []

with open("data/employees.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)

print("Rows read:", len(employees))


# 2. Write employees.json
with open("data/employees.json", "w") as file:
    json.dump(employees, file, indent=4)


# 3. Write high_earners.csv
high_earners = [
    emp for emp in employees if emp["salary"] > 50000
]

with open("data/high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "department", "salary", "city"]
    )

    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


# 4. Call REST API
url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    print("\nFirst 3 API users:")

    for user in users[:3]:
        print(
            user.get("id"),
            "-",
            user.get("name"),
            "-",
            user.get("email")
        )

    # 5. Parse nested JSON fields using get()
    user_details = []

    for user in users:
        address = user.get("address", {})
        company = user.get("company", {})

        user_details.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "city": address.get("city"),
            "company": company.get("name")
        })

    # Save parsed result to users.json
    with open("data/users.json", "w") as file:
        json.dump(user_details, file, indent=4)

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)


# 6. Handle 404 error for /users/9999
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("404 request timed out")

except requests.exceptions.ConnectionError:
    print("404 request connection failed")

print("\nTask 2 completed")
