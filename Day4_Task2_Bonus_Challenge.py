
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read CSV file
df = pd.read_csv("employees.csv")

print(df.head())


# 1. BAR CHART - Average Salary per Department

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(14, 10))

plt.subplot(2, 2, 1)

bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.bar_label(bars, fmt="%.0f")


# 2. HISTOGRAM - Salary Distribution

plt.subplot(2, 2, 2)

plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")


# 3. SCATTER PLOT - ID vs Salary

plt.subplot(2, 2, 3)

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


# 4. LINE CHART - Monthly Sales

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

plt.subplot(2, 2, 4)

plt.plot(months, sales, marker="o")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)


# Display and save all charts

plt.tight_layout()

plt.savefig("all_charts.png")

plt.show()

plt.close()

print("All 4 charts saved successfully!")
