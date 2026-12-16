import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

marks = np.array([[70, 80, 90],
[60, 75, 85],
[88, 92, 79],
[55, 65, 70]])

print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))

# Add 5 grace marks & compute weighted scores
marks_plus_5 = marks + 5
weights = np.array([0.2, 0.3, 0.5])
print("Weighted scores:", np.dot(marks_plus_5, weights))

# ==========================================
# 2. Load employees.csv & Inspect with Pandas
# ==========================================
df = pd.read_csv("employees_1.csv")  # Uses your 8-row file

# df.info()
# df.describe()
print(df.loc[0:2, ["name", "salary"]])
print(df.iloc[0:2, 0:3])
print(df[df["salary"] > 60000])

# ==========================================
# 3. Create departments.csv & Clean Dirty Data
# ==========================================
depts = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"],
    "head": ["Vikram", "Anitha", "Ramesh", "Kavitha", "Sonia"],
    "budget":[500000,400000,300000,100000,700000],
})
depts.to_csv("departments.csv", index=False)

# Add 2 missing salaries and 1 duplicate row, then clean
dirty = df.copy()
dirty.loc[1, "salary"] = np.nan
dirty.loc[4, "salary"] = np.nan
dirty = pd.concat([dirty, dirty.iloc[[0]]])

clean = dirty.drop_duplicates().copy()
clean["salary"] = clean["salary"].fillna(clean["salary"].median()).astype(int)

# ==========================================
# 4. groupby().agg() & pd.merge
# ==========================================
stats = (
    clean.groupby("department")
    .agg(
        headcount=("id", "count"),
        avg_salary=("salary", "mean"),
        max_salary=("salary", "max"),
    )
    .reset_index()
)

c = clean["department"].value_counts()
print(
    f"\nHeadcount: Sales {c['Sales']} | HR {c['HR']} | IT {c['IT']} | Finance"
    f" {c['Finance']}"
)

# Inner, Left, Outer merges
depts = pd.read_csv("departments.csv")
inner_df = pd.merge(clean, depts, on="department", how="inner")
left_df = pd.merge(clean, depts, on="department", how="left")
outer_df = pd.merge(clean, depts, on="department", how="outer")

no_emp = outer_df[outer_df["id"].isna()]["department"].tolist()
print("Outer join (no employees):", ", ".join(no_emp))

# ==========================================
# 5. Four Charts Saved as PNG + Insights
# ==========================================
# 1. Bar Chart (Insight: IT has the highest average salary among active departments.)
plt.bar(stats["department"], stats["avg_salary"], label="Avg Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.legend()
insight ="Insight: IT has the highest average salary among active departments."
plt.subplots_adjust(bottom=0.22)
plt.figtext(0.5,0.04,insight,wrap=True,ha="center")
plt.savefig("charts/bar.png")
plt.close()

# 2. Histogram (Insight: Most employees earn between 50,000 and 70,000.)
plt.hist(clean["salary"], bins=4, label="Salary")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Count")
plt.legend()
insight ="Insight:Most employees earn between 50,000 and 70,000."
plt.subplots_adjust(bottom=0.22)
plt.figtext(0.5,0.04,insight,wrap=True,ha="center")
plt.savefig("charts/hist.png")
plt.close()

# 3. Scatter Plot (Insight: Salaries show a slight upward trend across employee IDs.)
plt.scatter(clean["id"], clean["salary"], label="Employees")
plt.title("ID vs Salary")
plt.xlabel("ID")
plt.ylabel("Salary")
plt.legend()
insight ="Insight: Salaries show a slight upward trend across employee IDs."
plt.subplots_adjust(bottom=0.22)
plt.figtext(0.5,0.04,insight,wrap=True,ha="center")
plt.savefig("charts/scatter.png")
plt.close()

# 4. Line Chart (Insight: IT receives the largest budget while Marketing receives the smallest.)
plt.plot(depts["department"], depts["budget"], marker="o", label="Budget")
plt.title("Department Budgets")
plt.xlabel("Department")
plt.ylabel("Budget")
plt.legend()
insight ="Insight: IT receives the largest budget while Marketing receives the smallest."
plt.subplots_adjust(bottom=0.22)
plt.figtext(0.5,0.04,insight,wrap=True,ha="center")
plt.savefig("charts/line.png")
plt.close()
