import pandas as pd

pd.set_option('display.max_columns',None)
pd.set_option('display.width',2000)

customers = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "customer_name": ["Ravi", "John", "Priya", "David", "Anita"]
})

print(customers)

customers = customers.set_index("customer_id")
print(customers)
customers = customers.reset_index()
print(customers)


orders = pd.DataFrame({
    "order_id": [1001, 1002, 1003, 1004, 1005],
    "cust_id": [101, 102, 103, 103, 107],
    "order_amount": [5000, 3000, 4500, 2000, 7000]
})
print(orders)

payments = pd.DataFrame({
    "payment_id": [501, 502, 503, 504],
    "order_id": [1001, 1002, 1003, 1005],
    "payment_status": ["Success", "Failed", "Success", "Pending"]
})

joined_op = (customers.merge(orders,
                left_on="customer_id",
                right_on='cust_id',
                how="inner").
                merge(payments,on='order_id', how='inner'))


# df = pd.merge(
#     customers,
#     orders,
#     left_on=["customer_id", "region"],
#     right_on=["cust_id", "order_region"],
#     how="inner"
# )

# print(df)

# customer c inner join order o on c.customer_id =  o.cust_id and c.region=o.order_region
