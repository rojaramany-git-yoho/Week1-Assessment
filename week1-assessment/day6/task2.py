import csv
import json

# 1. Read employees_1.csv
with open("employees_1.csv", "r") as f:
  employees = list(csv.DictReader(f))

# 2. Write employees.json
with open("employees.json", "w") as f:
  json.dump(employees, f, indent=4)

# 3. Filter salary > 50000 and write high_earners.csv
with open("high_earners.csv", "w", newline="") as f:
  writer = csv.writer(f)
  writer.writerow(["id", "name", "department", "salary", "city"])
  high_earners_count = 0
  for emp in employees:
    if int(emp["salary"]) > 50000:
      writer.writerow(emp.values())
      high_earners_count += 1

print("Rows read:",len(employees) ,"|", "High earners:", high_earners_count)

import os
from dotenv import load_dotenv

#  Load variables from .env into the environment
load_dotenv()

# 2. Read the API_KEY
api_key = os.getenv("API_KEY")

print("Loaded API Key:", api_key)

# --------------------------
import requests
from requests.exceptions import ConnectionError, HTTPError, Timeout

# 1. GET /users with timeout=5 and print first 3 users
try:
  response = requests.get(
      "https://jsonplaceholder.typicode.com/users", timeout=5
  )
  response.raise_for_status()  # Raises HTTPError for bad status codes (like 404)

  users = response.json()
  for user in users[:3]:
    print(user["id"], user["name"], user["email"])

except Timeout:
  print("Error: The request timed out.")
except ConnectionError:
  print("Error: Could not connect to the server.")
except HTTPError as e:
  print("HTTP Error:", e)

# 2. Test 404 error handling on /users/9999
try:
  res_404 = requests.get(
      "https://jsonplaceholder.typicode.com/users/9999", timeout=5
  )
  res_404.raise_for_status()

except Timeout:
  print("Error: The request timed out.")
except ConnectionError:
  print("Error: Could not connect to the server.")
except HTTPError as e:
  print("Caught 404 Error:", e.response.status_code)


import json
import requests
url = "https://jsonplaceholder.typicode.com/users"
users = requests.get(url).json()
result = [
    {"name": u.get("name"), 
     "city": u.get("city")}
    for u in users
]
json.dump(result, open("users.json", "w"), indent=4)






