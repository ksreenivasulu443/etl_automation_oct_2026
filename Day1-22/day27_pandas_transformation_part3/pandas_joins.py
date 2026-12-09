import pandas as pd
pd.set_option('display.max_columns',None)
pd.set_option('display.width',2000)
# ============================================================
# DATAFRAME 1: CUSTOMERS
# ============================================================

customers = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 106],
    "region": ["South", "North", "South", "West", "East", "North"],
    "customer_name": ["Ravi", "John", "Priya", "David", "Anita", "Mike"]
})

print("=" * 100)
print("CUSTOMERS")
print(customers)


# ============================================================
# DATAFRAME 2: ORDERS
# ============================================================

orders = pd.DataFrame({
    "order_id": [1001, 1002, 1003, 1004, 1005, 1006],
    "customer_id": [101, 102, 103, 103, 105, 107],
    "customer_name": ["South", "North", "South", "North", "East", "West"],
    "order_amount": [5000, 3000, 4500, 2000, 7000, 1500]
})

print("=" * 100)
print("ORDERS")
print(orders)

# print("Inner join")
# print("=" * 100)
# print(pd.merge(left=customers, right=orders, how='inner', left_on="customer_id", right_on="cust_id"))
# print("left join")
# print("=" * 100)
# print(pd.merge(left=customers, right=orders, how='left', left_on="customer_id", right_on="cust_id"))
# print("right join")
# print("=" * 100)
# print(pd.merge(left=customers, right=orders, how='right', left_on="customer_id", right_on="cust_id"))
# print("full join")
# print("=" * 100)
# print(pd.merge(left=customers, right=orders, how='outer', left_on="customer_id", right_on="cust_id"))
# print("cross join")
# print("=" * 100)
# print(pd.merge(left=customers, right=orders, how='cross'))

print(pd.merge(left=customers, right=orders,
               how='outer',
               left_on="customer_id",
               right_on="customer_id",
               suffixes=('_c', '_o'), indicator=True).query(' _merge != "both" '))





