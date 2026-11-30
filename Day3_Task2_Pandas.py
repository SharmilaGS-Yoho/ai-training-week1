import pandas as pd


df = pd.read_csv("employees.csv")




# df.info() -It displays:
# - Number of rows.
# - Number of columns.
# - Column names.
# - Non-null values.
# - Data types.
# - Memory usage.
#print(df.info())


# df.head() - able to display specific from the start of the index
#print("First 3 Rows:",df.head(3))


# df.describe(): It provides:
# - Count
# - Mean
# - Standard deviation
# - Minimum
# - 25%, 50%, 75% percentiles
# - Maximum
#print(df.describe())


#Select name and salary column

#print(df[["name","salary"]])

# use df.loc and df.iloc


print("Chennai:",", ".join(df.loc[df["city"] == "Chennai", "name"]))

print(df.iloc[0:3, 1:3])

high_salary = df[df["salary"] > 50000]
print("Salary Above 50000 :",high_salary.shape[0]," employees")

df.columns = df.columns.str.strip()

# Filter IT employees
it_employees = df.loc[df["department"] == "IT", "name"].tolist()

print("IT Department employees:", ", ".join(it_employees))