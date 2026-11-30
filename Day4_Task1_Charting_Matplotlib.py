#Week 1
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read CSV file
df = pd.read_csv("employees.csv")

print(df.head())



# 1. BAR CHART - Average Salary per Department


avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))


bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
plt.bar_label(bars, fmt="%.0f")

plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()
plt.close()



# 2. HISTOGRAM - Salary Distribution


plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("histogram.png")
plt.show()
plt.close()



# 3. SCATTER PLOT - ID vs Salary


plt.figure(figsize=(8, 5))

for department in df["department"].unique():

    department_data = df[df["department"] == department]

    plt.scatter(
        department_data["id"],
        department_data["salary"],
        label=department
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

plt.legend(title="Department")

plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.show()
plt.close()



# 4. LINE CHART - Monthly Sales


months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()
plt.savefig("line_chart.png")
plt.show()
plt.close()


print("All 4 charts saved successfully!")




