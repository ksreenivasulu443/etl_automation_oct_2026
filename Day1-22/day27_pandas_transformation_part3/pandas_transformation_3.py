import pandas as pd
from pandasql import sqldf

customers = pd.DataFrame({
    "customer_id": [101, 103, 103, 104, 105, 106,101],
    "region": ["South", "North", "South", "West", "East", "North","South"],
    "customer_name": ["Ravi", "John", "Priya", "David", "Anita", "Mike","Ravi"]
})

print(customers)
#
# print(sqldf("select distinct customer_id,region,customer_name from customers"))

# print(customers.drop_duplicates(inplace=False))# Entire row duplicate
# # print(customers.drop_duplicates(subset=["customer_id"], keep="last"))#
#
# customers = customers.drop_duplicates()

# print(sqldf("select  customer_id,count(1) from customers group by customer_id having count(1)>1"))

# print(len(customers)) # 7
# print(len(customers.drop_duplicates(subset="customer_id", keep="last"))) # 5
# def duplicate_check(df,key_column):
#     if len(df) == len(df.drop_duplicates(subset=key_column, keep="last")):
#         print("no duplicates")
#     else:
#         print("duplicates")

