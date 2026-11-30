import pandas as pd

orders = pd.read_csv("orders.csv")
customers= pd.read_csv("customers.csv")

orders = orders.drop_duplicates()

customers = customers.drop_duplicates()

# Inner join - orders with customers using an inner join on customer_id
result = pd.merge(orders, customers, on="customer_id", how="inner")

print("Inner join rows ","(Customer ",len(result)," Dropped)")


# left join - no order customer name
result = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="left",
    indicator=True
)
no_orders = result[result["_merge"] == "left_only"]



for name in no_orders["name"]:
    print("No Order Placed:",name)
# Outer join - No customer record 
result = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="outer",
    indicator=True
)


customers_records = result[result["_merge"] == "right_only"]



for customer_id in customers_records["customer_id"]:
    print("Order without customer: customer_id",customer_id)

#Use pd.concat to combine two monthly order files and then repeat the groupby.

month1 = pd.read_csv("month1.csv")
month2 = pd.read_csv("month2.csv")

print("Month1 Orders:")
print(month1)

print("\nMonth2 Orders:")
print(month2)

all_orders = pd.concat([month1, month2], ignore_index=True)

print("\nCombined Orders:")
print(all_orders)

result = all_orders.groupby("customer_id").agg(
    Total_Orders=("order_id", "nunique"),
    Total_Amount=("amount", "sum"),
    Average_Amount=("amount", "mean"),
    Maximum_Amount=("amount", "max"),
    Minimum_Amount=("amount", "min")
)


print("\nCustomer Order Summary:")
print(result)


# Explain in 3 lines when you would use each join type
# Inner Join: Use when you need only matching records from both datasets.
# Left Join: Use when you need all records from the left dataset and matching 
# records from the right dataset.
# Outer Join: Use when you need all records from both datasets, 
# including unmatched records.