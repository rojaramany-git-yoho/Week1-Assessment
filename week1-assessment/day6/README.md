# Setup Steps

git clone https://github.com/rojaramany-git-yoho/Week1-Assessment 
cd week1-assessment

# Create and activate a virtual environment:

# Windows (PowerShell)
python -m venv myenv
.\myenv\Scripts\Activate.ps1

# Install required dependencies:

pip install numpy pandas matplotlib python-dotenv requests

# Configure environment variables:
API_KEY=your_api_key_here

# Run the script:
scripts in - Week1-Assessment/Day 6 folder

# Summary of Findings
# TASK 1&2
1. High Earners & City: Out of 8 employees, 5 earn above ₹50,000 and 4 are based in Chennai.
2. Bonuses & Raises: A ₹7,000 bonus cap limits the top 4 earners, while a 10% raise scales salaries from ₹33,000 to ₹99,000.
3. Threshold Break: Sequential salary scanning stops at Karthik (₹90,000), the first employee above ₹85,000.
4. OOP Validation: Employee calculates annual pay (Priya: ₹600,000) and blocks negative salaries (-5000) using InvalidSalaryError.
5. Files & API: Exported 8 records to employees.json and 5 to high_earners.csv, while safely catching a 404 error on /users/9999.
# TASK 3&4
1. Student Performance: Adding 5 grace marks increased overall student weighted scores, with Student 3 achieving the highest weighted average (89.7).
2. Department Headcount: Across the 8 active employees, IT has the largest team (3 members), followed by Sales (2), HR (2), and Finance (1).
3. Salary Distribution: Most employees earn in the mid-to-upper bracket between ₹50,000 and ₹70,000, with IT recording the highest average departmental salary.
4. Unassigned Department: An outer merge with departments.csv revealed that Marketing currently has no assigned employees despite having a ₹700,000 budget.
5. Budget Allocation: Marketing holds the highest allocated budget (₹700,000), whereas Finance operates with the smallest budget (₹100,000).