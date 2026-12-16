import pandas as pd

df = pd.read_csv("employees_1.csv")

# மிக எளிமையான போனஸ் ஃபங்ஷன்
def bonus(salary):
    total = salary * 0.1 + 1000
    if total > 7000:
        total = 7000
    return total

# ஒவ்வொரு வரிசையாகப் பிரிண்ட் செய்தல்
for i, row in df.iterrows():
    print(row["name"], row["salary"], bonus(row["salary"]))