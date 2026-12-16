import pandas as pd

# 1. Read CSV and convert salary to integer
df = pd.read_csv("employees_1.csv")
df["salary"] = df["salary"].astype(int)

# 2. Names with salary above 50,000
above_50k = []
for index, row in df.iterrows():
  if row["salary"] > 50000:
    above_50k.append(row["name"])

print("Above 50000:", above_50k)

# 3. 10% raise using map and lambda
raised = list(map(lambda x: round(x * 1.10), df["salary"]))
print("10% Raise:", raised)

# 4. Chennai employee names using filter and lambda
records = df.to_dict("records")
chennai_rows = list(filter(lambda row: row["city"] == "Chennai", records))

chennai_names = []
for row in chennai_rows:
  chennai_names.append(row["name"])

print("Chennai:", chennai_names)

#for Loop through each row
for index, row in df.iterrows():
  salary = int(row["salary"])

  # Skip if salary is 0
  if salary == 0:
    continue

  print(row["name"], salary)

  # Stop the loop completely after finding the first salary above 85,000
  if salary > 85000:
    print("Stopping: found salary above 85000")
    break
