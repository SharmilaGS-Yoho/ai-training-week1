import pandas as pd


df = pd.read_csv("orders.csv")


print(df)
#missing values with df.isna().sum() and duplicates with df.duplicated()
print()
print("Missing values:",df.isna().sum()["amount"])


print("Duplicates:",df.duplicated().sum())
#Remove the duplicate row and fill the missing amount with the median
df = df.drop_duplicates()

df["amount"] = df["amount"].fillna(df["amount"].median())
print("Median used:", df["amount"].median())

#amount is numeric and order_id is a string
df["amount"] = df["amount"].astype(int)
df["order_id"] = df["order_id"].astype(str)

#print(df.dtypes)



result = df.groupby("customer_id").agg(
    Order=("order_id", "count"),
    Total=("amount", "sum"),
)

print(result)

