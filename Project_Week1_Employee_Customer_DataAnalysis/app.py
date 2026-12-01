
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configure the dashboard
st.set_page_config(
    page_title="Employee Analysis Dashboard",
    layout="wide"
)

st.title("Employee Data Analysis Dashboard")
st.write("Explore employee salary and age distribution.")

# Load cleaned dataset
df = pd.read_csv("data/clean_data.csv")

# Display dataset information
st.subheader("Dataset Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Employees", len(df))

with col2:
    st.metric("Total Departments", df["Department"].nunique())

# Chart 1: Average Salary by Department
st.subheader("1. Average Monthly Income by Department")

avg_salary = df.groupby("Department")["MonthlyIncome"].mean()

fig1, ax1 = plt.subplots(figsize=(8, 4))
ax1.bar(avg_salary.index, avg_salary.values)
ax1.set_xlabel("Department")
ax1.set_ylabel("Average Monthly Income")
ax1.set_title("Average Income by Department")
plt.xticks(rotation=15)

st.pyplot(fig1)
plt.close(fig1)

# Chart 2: Employee Age Distribution
st.subheader("2. Employee Age Distribution")

fig2, ax2 = plt.subplots(figsize=(8, 4))
ax2.hist(df["Age"], bins=10, edgecolor="black")
ax2.set_xlabel("Age")
ax2.set_ylabel("Number of Employees")
ax2.set_title("Employee Age Distribution")

st.pyplot(fig2)
plt.close(fig2)

st.success("Employee analysis dashboard loaded successfully!")
